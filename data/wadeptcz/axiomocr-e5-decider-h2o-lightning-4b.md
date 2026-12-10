# WadePTCZ/AxiomOCR-E5-decider-h2o-lightning-4b

## Resumen

AxiomOCR E5 es la quinta variante de una tubería de OCR y extracción de campos para documentos financieros taiwaneses (facturas y recibos) desarrollada por el usuario independiente WadePTCZ. No es un modelo único, sino un paquete de inferencia que combina detectores y reconocedores PaddleOCR (PP-OCRv6_medium_det, PP-OCRv6_medium_rec y ch_RepSVTR_rec) con un modelo de decisión de 4B parámetros, H2O-Lightning-4B de H2O.ai, que actúa exclusivamente como selector entre candidatos ya generados por las etapas previas.

La innovación clave es el enfoque "knowledge-first": la tubería E4 (solver de restricciones de dominio más capa de conocimiento con el registro fiscal taiwanés) resuelve la mayoría de campos; solo los campos ambiguos se envían al modelo de decisión, que evalúa opciones mediante probabilidades de la letra de opción en lugar de generar texto libre. Esto elimina el riesgo de alucinación de caracteres nuevos y reduce el coste computacional frente a un VLM completo.

El modelo es relevante para quienes necesitan extracción estructurada de datos de facturas con garantías de trazabilidad y sin generación libre. Requiere GPU NVIDIA con aproximadamente 9 GB de VRAM y depende obligatoriamente del repositorio E4. La licencia es mixta: los pesos de terceros son Apache-2.0, pero los parámetros propios del proyecto no tienen licencia seleccionada todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tubería híbrida: detección DB (LCNetV4 + RepLKFPN), reconocimiento CTC (LCNetV4 + EncoderWithLightSVTR), segundo reconocedor SVTRv2 y modelo de decisión transformer decoder-only (H2O-Lightning-4B, base Qwen3.5-4B) |
| Parametros totales | Detector 15,5M; reconocedor principal 19M; segundo reconocedor ~6,3M; modelo de decisión 4B (total del paquete ~4,04B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Mixta: pesos de terceros Apache-2.0; parámetros propios del proyecto sin licencia seleccionada (denominada "axiomocr-mixed") |
| Formato de pesos | Safetensors (61 archivos, 8,9 GB; repo de 9,5 GB) |

## Arquitectura y entrenamiento

La tubería sigue un diseño en cascada de cinco etapas (E1 a E5). E1 realiza OCR de página completa con PaddleOCR; E1b reconoce cada campo una sola vez; E2 aplica aumentos de test-time con voto multi-pista; E3 usa CTC con conjunto de caracteres restringido y N-best; E4 añade un solver de restricciones de dominio y una capa de conocimiento basada en el registro fiscal taiwanés (registry.sqlite). E5 incorpora el modelo de decisión H2O-Lightning-4B, que recibe recortes ajustados de la imagen y formula preguntas de opción múltiple con orden aleatorizado para mitigar sesgos posicionales. El modelo no genera texto: se extrae la probabilidad de cada letra de opción y se selecciona la más probable, y solo se sustituye un valor cuando hay evidencia suficiente.

No se dispone de información sobre el número de tokens de entrenamiento ni sobre si hubo RLHF o DPO en el modelo de decisión; H2O-Lightning-4B se usa tal cual, sin modificar sus pesos. El proyecto sí entrena o ajusta componentes propios: el gate JSON (E5_gate.json), los parámetros del solver, un ranker en formato pickle (kie_ranker.pkl, scikit-learn) y un modelo LiLT para nombres de comercio. Los reconocedores PaddleOCR se usan en su versión oficial sin modificación, verificable mediante archivos SHA256SUMS.txt.

## Capacidades

- Detección y reconocimiento de texto en imágenes y PDF de facturas y recibos taiwaneses, con soporte de chino e inglés.
- Extracción de campos clave (key information extraction): fechas, totales, vendedor, número de identificación fiscal y otros slots de esquema.
- Resolución de ambigüedades mediante selección entre candidatos existentes, sin generación de caracteres nuevos.
- Segunda lectura de campos de fecha con un reconocedor alternativo (ch_RepSVTR_rec) para generar candidatos adicionales.
- Capa de conocimiento con el registro nacional de contribuyentes de Taiwán para validar y corregir valores.
- Soporte de PDF multipágina: cada página se procesa como una imagen independiente.
- Detección opcional de casillas (checkboxes), QR de factura electrónica y aumento de resolución de imagen.
- Salida JSON estructurada y uniforme entre todas las variantes E1-E6, con trazabilidad por sistema en cada campo.
- No soporta tool calling, agentes, razonamiento multi-paso general ni visión más allá del OCR de documentos.

## Casos de uso

- Automatización de contabilidad en pymes taiwanesas: la tubería extrae fecha, total, vendedor y número de identificación fiscal de facturas escaneadas y las valida contra el registro fiscal, reduciendo la introducción manual de datos.
- Procesamiento masivo de recibos de gastos: el modelo de decisión solo interviene en campos ambiguos, lo que permite procesar lotes grandes con revisión humana únicamente en los casos marcados por el gate (0,04 campos por página enviados a revisión en el conjunto sintético de referencia).
- Digitalización de archivos históricos de facturas: el soporte de PDF multipágina y la salida JSON por página facilitan la ingesta en bases de datos o sistemas ERP.
- Validación de proveedores: la capa de conocimiento con el registro de contribuyentes permite verificar que el número de identificación fiscal del vendedor existe y coincide con el nombre detectado.
- Auditoría fiscal con trazabilidad: cada campo incluye los valores de las siete variantes (E1-E6) y las banderas de restricciones, lo que permite reconstruir por qué se eligió un valor concreto.
- Integración en aplicaciones web internas: el repositorio incluye una aplicación web (FastAPI en el puerto 8000) que acepta imágenes o PDF y devuelve el JSON estructurado, útil para prototipos y demos.
- Extracción de datos para conciliación bancaria: los slots de total y fecha, validados por restricciones de dominio, alimentan sistemas de conciliación con menos errores de transcripción.

## Benchmarks y rendimiento

| Conjunto / metrica | Resultado | Notas |
|---|---|---|
| Conjunto sintético taiwanés PO | 99,70% | Con α = 1%, 0,04 campos por página enviados a revisión humana |
| Comparación con E4K en 6 conjuntos (3.137 pares) | No peor que E4K en ningún caso | Comparación por pares |

Los datos proceden de la model card del autor y se refieren a un conjunto sintético; los conjuntos de desarrollo y test se etiquetan como tales en el repositorio GitHub (findings.md). No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9 GB para la tubería completa con el modelo de decisión de 4B en precisión completa; el modo CPU es funcional pero muy lento.
- GPU recomendadas: NVIDIA con al menos 9-12 GB de VRAM; una RTX 3060 de 12 GB o RTX 4070 deberían ser suficientes para el modelo de decisión, aunque no se especifican modelos concretos probados.
- Cabe en GPU de consumo: sí, siempre que disponga de 9 GB o más de VRAM; las GPU de 8 GB no son suficientes para la variante E5.
- Opciones de despliegue: la aplicación web incluida (webapp/app.py) y el runner de Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que el modo CPU es "muy lento" y que E5 requiere GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AxiomOCR E5 | ~4,04B (tubería) | No disponible | OCR PaddleOCR + solver de restricciones + selector 4B | Mixta (propia sin definir + Apache-2.0) | Hugging Face, 0 descargas |
| AxiomOCR E4 | ~40M (solo PaddleOCR) | No disponible | OCR + solver de restricciones, sin VLM | Mixta | Hugging Face |
| AxiomOCR E6 | ~4,04B + OCRia-1 | No disponible | Doble lector: E4/E5 + OCRia-1 | Mixta | Hugging Face |
| H2O-Lightning-4B | 4B | No disponible | LLM decoder-only base Qwen3.5-4B | Apache-2.0 | Hugging Face (h2oai) |

La comparación con modelos de OCR genéricos o VLMs de extracción de documentos no está disponible en la información proporcionada. E5 se distingue de E4 por añadir el selector de 4B y de E6 por no incluir el segundo lector VLM.

## Limitaciones y advertencias

- Dependencia obligatoria del repositorio E4: sin sus datos (registry.sqlite, kie_ranker.pkl, webapp_data) la tubería E5 no funciona.
- El modelo de decisión no genera texto nuevo; si todos los candidatos son incorrectos, el selector no puede corregirlos.
- Idiomas limitados a chino e inglés y dominio limitado a documentos financieros taiwaneses; no es un OCR generalista.
- Los resultados de 99,70% proceden de un conjunto sintético, no de datos reales; el rendimiento en producción puede diferir.
- Licencia ambigua: los parámetros propios del proyecto no tienen licencia seleccionada, lo que impide un uso comercial claro sin contactar con el autor.
- El archivo kie_ranker.pkl es un pickle de scikit-learn y debe cargarse solo desde fuentes de confianza por riesgo de ejecución de código.
- Riesgo de alucinación bajo en la selección de opciones, pero la capa de conocimiento depende de la actualización del registro fiscal taiwanés.
- Sin datos publicados sobre sesgos, latencia, throughput ni comportamiento con imágenes de baja calidad.
- Cero descargas y cero likes en Hugging Face en la fecha de consulta; proyecto muy reciente y sin validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WadePTCZ/AxiomOCR-E5-decider-h2o-lightning-4b
- Repositorio GitHub del proyecto: https://github.com/wadePTCZ/AxiomOCR
- Modelo dependiente E4: https://huggingface.co/WadePTCZ/AxiomOCR-E4-constraint-solver
- Variante E1: https://huggingface.co/WadePTCZ/AxiomOCR-E1-fullpage-ocr
- Variante E1b: https://huggingface.co/WadePTCZ/AxiomOCR-E1b-roi-rec-once
- Variante E2: https://huggingface.co/WadePTCZ/AxiomOCR-E2-tta-multitrack-vote
- Variante E3: https://huggingface.co/WadePTCZ/AxiomOCR-E3-charset-ctc-nbest
- Variante E6: https://huggingface.co/WadePTCZ/AxiomOCR-E6-dual-reader-ocria1
- Modelo de decisión H2O-Lightning-4B: https://huggingface.co/h2oai/h2o-lightning-4b
- Modelos PaddleOCR: https://huggingface.co/PaddlePaddle
- Paper PP-OCRv6 (arXiv 2606.13108): https://arxiv.org/abs/2606.13108
- Paper SVTRv2 (Du et al., ICCV 2025): no disponible como enlace directo en la información proporcionada
