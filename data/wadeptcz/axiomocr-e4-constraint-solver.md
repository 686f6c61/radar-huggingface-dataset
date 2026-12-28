# WadePTCZ/AxiomOCR-E4-constraint-solver

## Resumen

AxiomOCR E4 (constraint solver) es la variante por defecto de la familia AxiomOCR, una tubería de OCR y extracción de campos para documentos financieros taiwaneses (facturas, recibos y comprobantes) desarrollada por el usuario WadePTCZ. En lugar de apoyarse en un modelo de visión-lenguaje, combina PaddleOCR (detección y reconocimiento) con un solver de restricciones que selecciona, entre los candidatos de OCR, la combinación de valores que satisface simultáneamente reglas aritméticas (cantidad × precio = importe, suma = subtotal, impuesto del 5 %, total), validación de dígito de control del número de identificación fiscal taiwanés, coherencia de fechas y correspondencia con la cifra en letras.

Sobre esa capa de resolución se añade una capa de conocimiento de dominio (registro mercantil taiwanés, tabla de calles, gramática de fechas) y varios módulos de enlazado clave→valor: reglas heurísticas, clasificadores de gradiente boosting (direcciones, nombres de vendedor, claves) y linkers neuronales basados en LiLT y GeoLayoutLM. El paquete ocupa 4,8 GB en el repositorio, con pesos en safetensors y ONNX, y está pensado para despliegues sin GPU de gran tamaño: el pipeline principal no requiere VLM ni LLM.

Su relevancia radica en el enfoque: para documentos de estructura muy reglada y con restricciones verificables, propone sustituir la generación libre por búsqueda restringida sobre candidatos de OCR, lo que reduce el riesgo de alucinación a costa de depender fuertemente de la cobertura de las reglas y del dominio taiwanés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline híbrido: detector y reconocedores PaddleOCR (PP-OCRv6 + RepSVTR) con solver de restricciones; clasificadores GBDT y linkers neuronales LiLT / GeoLayoutLM opcionales |
| Parámetros totales | No disponible (no desglosado por componente; repositorio de 4,8 GB, 59 archivos) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo OCR/imagen-a-texto; no hay ventana de contexto de texto) |
| Tipos de cuantización | fp16 (LiLT seller ranker), fp32 (linkers neuronales); pesos ONNX y safetensors; el resto como checkpoints de PaddleOCR |
| Idiomas soportados | zh, en |
| Licencia | axiomocr-mixed (licencia personalizada "other"); varios componentes con límites no comerciales (XFUND: CC BY-NC-SA 4.0) |
| Formato de pesos | safetensors, ONNX, checkpoints PaddleOCR, archivos pickle (.pkl) y SQLite (knowledge/registry.sqlite) |

## Arquitectura y entrenamiento

El componente base es PaddleOCR: `PP-OCRv6_medium_det` para detección de texto, `PP-OCRv6_medium_rec` (reconocimiento CTC) y `ch_RepSVTR_rec` como segundo reconocedor para campos de fechas. Sobre las candidaturas de E2 (votación multi-trayecto con TTA) y E3 (CTC con conjunto de caracteres restringido y N-best), el módulo E4 ejecuta un MAP de restricciones: explora combinaciones de candidatos y puntúa las que cumplen restricciones aritméticas, de dígito de control, de formato de fecha y de concordancia entre cifras y texto en letras. A continuación la capa de conocimiento K1–K9 consulta el registro de empresas taiwanés, la tabla de calles y el gramático de fechas para seleccionar o derivar valores sin generar caracteres nuevos.

El enlazado clave→valor se resuelve en cascada: primero reglas (con tolerancia a errores de lectura de la clave y casillas de verificación), después un enlazador neuronal opcional (`kv_neural_NEW/`) que promedia las probabilidades de LiLT-InfoXLM y GeoLayoutLM sobre pares de segmentos OCR y completa solo las claves o valores que las reglas no cubren (umbral 0,5). Los modelos neuronales se entrenaron con segmentos OCR de 13 conjuntos públicos (XFUND en 7 idiomas, FUNSD, CORD, WildReceipt, SROIE, FATURA, factura china de IVA; 4 699 documentos de entrenamiento). El modelo card indica que no se usaron documentos privados de usuarios ni para entrenar ni para seleccionar checkpoints.

Además, el repositorio incluye `kv_phase33/`: modelos de reconocimiento PP-OCRv6 afinados y dos codificadores bidireccionales con entrenamiento de enmascarado de caracteres (mmBERT-base y LoRA sobre EuroBERT-2.1B) con un verificador y una puntuación de fiabilidad q por pareja.

## Capacidades

- Detección y reconocimiento de texto en imágenes de documentos (zh/en).
- Extracción de información clave (KIE) en facturas, recibos y comprobantes taiwaneses.
- Resolución de campos con restricciones verificables: coherencia aritmética, impuesto del 5 %, dígito de control del número de identidad fiscal, fechas y concordancia cifra-letras.
- Capa de conocimiento de dominio taiwanés: registro mercantil, tabla de calles, gramática de fechas, compradores conocidos.
- Enlazado clave → valor mediante reglas y, opcionalmente, modelos neuronales (LiLT/GeoLayoutLM).
- Clasificación y ranking de líneas candidatas (dirección, nombre de vendedor, claves de campo) con GBDT.
- Manejo de disposición de documentos y roles de campo en recibos extranjeros (XFUND).
- Sin modo de razonamiento ni capacidades de vídeo, audio o generación abierta de texto.
- Módulos opcionales que complementan E4: E5 (modelo decisor H2O-Lightning-4B que elige entre candidatos) y E6 (fusión con un segundo lector OCRia-1), distribuidos como repositorios separados.
- Exactitud de `kv_phase33/` documentada con reservas: F1 69,1 [63,0; 74,4], recuperación 63,2 %, precisión 76,2 % sobre 69 documentos no vistos; en la franja de alta confianza (q ≥ 0,8) precisión del 91,5 % cubriendo el 43,3 % de las respuestas.

## Casos de uso

- Digitalización de facturas y recibos taiwaneses en procesos de contabilidad: E4 extrae cantidad, precio unitario, importe, subtotal, impuesto y total y valida que los importes cuadren entre sí, lo que permite detectar errores de OCR sin revisión humana en los campos coherentes.
- Integración con ERP o software de gastos: el enlazado clave→valor identifica número de factura, fecha, cifra en letras, vendedor y comprador, y la capa de registro mercantil normaliza el nombre de la empresa a partir de su número de identificación fiscal.
- Verificación automática de comprobantes de gastos de empresa: el dígito de control del número de identificación fiscal y la concordancia entre total numérico y letras filtran recibos alterados o ilegibles antes de aprobarlos.
- Extracción de formularios y documentos administrativos: para recibos fuera de dominio financiero, el enlazador neuronal (`kv_neural_NEW/`) completa las parejas clave→valor que las reglas no resuelven, útil en formularios, informes y documentos con diseños variados.
- Procesamiento de documentos fiscales en varios idiomas (chino, inglés y otros idiomas de XFUND): el enlazador entrenado con XFUND y el ranking de líneas de vendedor permiten extraer campos de recibos extranjeros con diseños no vistos.
- Despliegue en servidores sin GPU: el flujo principal (E1–E4) utiliza PaddleOCR sobre CPU, y los linkers neuronales se pueden desactivar con `KV_NEURAL=0`; el repositorio documenta un consumo de GPU de unos 3 GB y entre 0,3 y 0,8 s por página cuando se activan.
- Revisión asistida y priorización de casos dudosos: con `kv_phase33/` se puede ordenar las parejas por fiabilidad q y enviar a revisión manual solo las de baja confianza; el model card indica que con q ≥ 0,8 la precisión es del 91,5 % sobre el 43,3 % de las respuestas cubiertas.
- Auditoría de calidad de una tubería OCR propia: los conjuntos concretos y las métricas publicadas sirven como referencia para comparar una implementación interna con un enfoque basado en restricciones en lugar de un VLM.

## Benchmarks y rendimiento

| Evaluación | Conjunto | Métrica | Resultado |
|---|---|---|---|
| Label → value de `kv_phase33/` | 69 documentos escaneados no vistos, 1 835 pares | F1 | 69,1 [63,0; 74,4] |
| Label → value de `kv_phase33/` | Mismo conjunto | Recuperación / Precisión | 63,2 % / 76,2 % |
| E4 + `kv_neural_NEW/` (línea base) | Mismo conjunto | Métrica comparable | 35,3 |
| Franja de alta confianza de `kv_phase33/` | q ≥ 0,8 (43,3 % de respuestas) | Precisión | 91,5 % |

No se han publicado resultados de benchmarks de E4 (exactitud completa de la extracción de campos, tiempos por página más allá de la horquilla indicada o comparaciones con modelos genéricos) en la información disponible. El model card indica explícitamente que el objetivo de `kv_phase33/` (recuperación y precisión ≥ 90 %) no se alcanzó y que la referencia de respuestas fue anotada por un asistente (Claude) sin revisión humana.

## Requisitos de hardware

- Peso del repositorio: 4,8 GB (59 archivos), que incluye tres modelos PaddleOCR, pesos ONNX, safetensors de LiLT y GeoLayoutLM, clasificadores `.pkl` y la base SQLite de conocimiento.
- Flujo principal E4 (sin linkers neuronales): ejecutable en CPU; las GPU no son imprescindibles. La memoria en RAM depende de los modelos PaddleOCR y del registro SQLite cargado.
- Linkers neuronales `kv_neural_NEW/`: el model card estima unos 3 GB de VRAM y entre 0,3 y 0,8 s por página en GPU; sin GPU se ejecuta en CPU, más lento.
- `kv_phase33/`: requiere descargar aparte los modelos base (mmBERT-base y EuroBERT-2.1B) además de los pesos del repositorio; no se da una estimación de VRAM en la información disponible.
- GPU recomendadas: no disponibles de forma explícita; por las cifras de memoria, cualquier GPU con ≥ 4 GB de VRAM sería suficiente para los linkers neuronales. No es un modelo que requiera A100, H100 ni RTX 4090.
- Despliegue: paquete PaddleOCR y scripts del repositorio GitHub; no se documenta soporte para vLLM, TGI, llama.cpp ni Ollama (no es un modelo de lenguaje). Variables de entorno: `KV_NEURAL=0` para desactivar los linkers neuronales.
- Latencia y throughput: solo se indica 0,3–0,8 s por página en GPU para los linkers neuronales; no hay cifras para el resto de la tubería ni para CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AxiomOCR E4 | Tubería OCR + solver de restricciones + KIE | zh, en | Sin ventana de contexto (imagen a texto) | axiomocr-mixed (componentes no comerciales) | Hugging Face + GitHub |
| AxiomOCR E1 / E1b / E2 / E3 | Misma tubería en etapas previas (OCR puro, TTA multitraza, CTC con N-best) | zh, en | Igual | Igual | Hugging Face |
| AxiomOCR E5 | E4 + decisor H2O-Lightning-4B | zh, en | Añade un modelo de lenguaje que elige entre candidatos | Igual | Hugging Face |
| AxiomOCR E6 | E4/E5 + segundo lector OCRia-1 | zh, en | Fusión de dos lectores | Igual | Hugging Face |
| PaddleOCR PP-OCRv6_medium | OCR general | Multilingüe | Sin extracción de campos | Apache-2.0 | PaddlePaddle |
| LiLT (nielsr/lilt-xlm-roberta-base) | Codificador de layout para KIE | Multilingüe | Extracción de pares clave-valor | MIT | Hugging Face |
| GeoLayoutLM-large | Modelo de relaciones para KIE | Inglés/multilingüe | Pares clave-valor en documentos | Apache-2.0 | AlibabaResearch |

No hay datos comparativos de exactitud de E4 frente a modelos de visión-lenguaje de OCR (tipo OCRia-1 u otros) en la información disponible; el model card solo cita las líneas base internas de la propia familia (E1–E6) y el resultado del módulo `kv_phase33/`.

## Limitaciones y advertencias

- Licencia mixta y restringida: la licencia `axiomocr-mixed` y varios componentes con datos de XFUND, FUNSD, SROIE y facturas chinas de IVA quedan limitados a uso no comercial; los archivos `kv_neural_NEW/M1.safetensors`, `kv_neural_NEW/M2.safetensors`, `kv_linker.pkl` y todo `kv_phase33/` se distribuyen bajo CC BY-NC-SA 4.0. No es apto para un producto comercial sin revisión jurídica.
- Validación parcial: el objetivo de recuperación y precisión ≥ 90 % en `kv_phase33/` no se alcanzó (F1 69,1; recuperación 63,2 %; precisión 76,2 %); las anotaciones de referencia fueron realizadas por un asistente de IA sin revisión humana.
- Sesgo de dominio: la capa de conocimiento y las reglas están diseñadas para el formato taiwanés (impuesto del 5 %, dígito de control del número de identificación fiscal taiwanés, registro mercantil y tabla de calles locales). Su eficacia fuera de ese contexto no está demostrada.
- Idiomas limitados a chino y en, con especialidad en chino tradicional taiwanés; no hay evaluación publicada en castellano ni en otros idiomas.
- Riesgo de falibilidad en la resolución de restricciones: cuando varias combinaciones satisfacen las reglas, o cuando el OCR pierde un campo crítico, el solver puede elegir un valor incorrecto; el propio diseño mitiga las alucinaciones al no generar texto nuevo, pero traslada el error a la fase de candidatos.
- Sin artefactos de reproducibilidad completos en el repositorio: modelos de 4,8 GB con múltiples componentes, pesos `.pkl`, dependencias PaddleOCR, torch y timm para los linkers neuronales, y modelos base externos que hay que descargar aparte para `kv_phase33/`.
- Cero descargas y cero likes en el momento de la consulta y autor único, sin revisión por pares de terceros; la única validación disponible es la publicada por el propio autor.
- La documentación de la model card está mayoritariamente en chino tradicional; la terminología y las fases internas (E1–E6, K1–K9, Phase 19–33) requieren consultar el repositorio de GitHub.
- No es un modelo de conversación ni de razonamiento general: no admite preguntas abiertas, ni etiquetas think, ni contexto textual largo, y su uso en tareas distintas de OCR de documentos no se ha evaluado.

## Enlaces

- Hugging Face E4: https://huggingface.co/WadePTCZ/AxiomOCR-E4-constraint-solver
- Repositorio de código: https://github.com/wadePTCZ/AxiomOCR
- E1 fullpage OCR: https://huggingface.co/WadePTCZ/AxiomOCR-E1-fullpage-ocr
- E1b ROI rec once: https://huggingface.co/WadePTCZ/AxiomOCR-E1b-roi-rec-once
- E2 TTA multitrack vote: https://huggingface.co/WadePTCZ/AxiomOCR-E2-tta-multitrack-vote
- E3 charset CTC nbest: https://huggingface.co/WadePTCZ/AxiomOCR-E3-charset-ctc-nbest
- E5 decider H2O-Lightning-4B: https://huggingface.co/WadePTCZ/AxiomOCR-E5-decider-h2o-lightning-4b
- E6 dual reader OCRia-1: https://huggingface.co/WadePTCZ/AxiomOCR-E6-dual-reader-ocria1
- Modelo base PP-OCRv6 médium det: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det
- Modelo base PP-OCRv6 médium rec: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- Modelo base ch_RepSVTR_rec: https://huggingface.co/PaddlePaddle/ch_RepSVTR_rec
- LiLT base (nielsr): https://huggingface.co/nielsr/lilt-xlm-roberta-base
- LiLT InfoXLM base: https://huggingface.co/SCUT-DLVCLab/lilt-infoxlm-base
- GeoLayoutLM (AdvancedLiterateMachinery): https://github.com/AlibabaResearch/AdvancedLiterateMachinery
- XFUND (conjunto de datos): https://github.com/doc-analysis/XFUND
- Documentación de kv_phase33: https://huggingface.co/WadePTCZ/AxiomOCR-E4-constraint-solver/blob/main/kv_phase33/MODEL_CARD.md
- Licencia axiomocr-mixed: https://huggingface.co/WadePTCZ/AxiomOCR-E4-constraint-solver/blob/main/README.md
