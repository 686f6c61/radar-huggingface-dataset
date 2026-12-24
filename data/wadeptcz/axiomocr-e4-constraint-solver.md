# WadePTCZ/AxiomOCR-E4-constraint-solver

## Resumen

AxiomOCR E4 (constraint solver) es la etapa de resolución de restricciones y capa de conocimiento de dominio de la línea AxiomOCR, un pipeline de OCR y extracción de campos orientado a documentos taiwaneses (facturas, recibos y albaranes) con una filosofía "zero-VLM": no utiliza modelos de lenguaje de gran tamaño ni modelos visión-lenguaje en su configuración por defecto. Desarrollado por el usuario WadePTCZ, el paquete combina los modelos PaddleOCR PP-OCRv6_medium_det, PP-OCRv6_medium_rec y ch_RepSVTR_rec con componentes propios (solucionador de restricciones aritméticas y de formato, capa de conocimiento con registro mercantil taiwanés y tabla de calles, y modelos de ranking de campos entrenados con gradient boosting).

Su relevancia radica en que ataca el problema de la fiabilidad en extracción de datos estructurados desde documentos sin depender de un VLM generativo: en lugar de "leer" un importe, el modelo selecciona entre los candidatos OCR producidos por las etapas E2/E3 aquel que satisface simultáneamente restricciones verificables (cantidad × precio unitario = importe, sumas de subtotales, IVA del 5%, dígito de control del número de identificación fiscal taiwanés, gramática de fechas y coincidencia entre el importe total y su expresión en letras). El repositorio ocupa 3,9 GB (46 archivos según la model card) y está publicado con licencia propia "axiomocr-mixed".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR sin VLM: detección y reconocimiento convolucionales/CTC (PP-OCRv6_medium_det, PP-OCRv6_medium_rec, ch_RepSVTR_rec) más solucionador de restricciones sobre candidatos, capa de conocimiento y rankers de gradient boosting (LightGBM/sklearn en pickle); opcionalmente LiLT (lilt-infoxlm-base) y GeoLayoutLM-large para enlazado key→value |
| Parametros totales | No disponible (no se publica el recuento de parámetros de los tres modelos PaddleOCR ni de los rankers; los componentes neuronales opcionales son lilt-infoxlm-base y GeoLayoutLM-large en fp32/fp16) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (procesamiento por página; no es un modelo autoregresivo con ventana de contexto) |
| Tipos de cuantizacion | No disponible como cuantización explícita; se publican pesos fp16 para LiLT y fp32 para los componentes neuronales opcionales |
| Idiomas soportados | Chino (zh) e inglés (en); orientado específicamente a documentos de Taiwán |
| Licencia | axiomocr-mixed (en Hugging Face: "other"); componentes neuronales opcionales M1/M2 bajo CC BY-NC-SA 4.0 y kv_linker.pkl restringido a uso no comercial |
| Formato de pesos | safetensors (componentes neuronales opcionales), PaddleOCR (det/rec), JSON de parámetros (E4_gate.json, solver_params.json), pickle (.pkl) y SQLite (registry.sqlite) |

## Arquitectura y entrenamiento

El sistema sigue una cascada explícita: PaddleOCR de detección y reconocimiento, análisis de maquetación, múltiples pasadas OCR con voto (E2), CTC restringido a juego de caracteres con N-best (E3) y, finalmente, el solucionador E4, que realiza un MAP sobre los candidatos produciendo la combinación que satisface de forma simultánea las restricciones aritméticas (Q × P = importe, Σ = subtotal, impuesto del 5 %, importe en letras = total), el dígito de control del número de identificación fiscal y la gramática de fechas. Después entra en juego la capa de conocimiento K1–K9, que utiliza el registro mercantil del Ministerio de Hacienda de Taiwán, una tabla de calles, compradores conocidos y gramática de fechas para seleccionar o derivar candidatos, sin generar caracteres nuevos.

Sobre esa base se añaden rankers propios entrenados con gradient boosting: clasificador de claves, ordenador de líneas de dirección (Fase 20), ordenador de líneas de nombre de comercio (Fase 19) y un enlazador key→value aprendido (Fase 22) entrenado sobre XFUND-zh. El componente neuronal opcional `kv_neural_NEW/` (Fase 32) incorpora LiLT y GeoLayoutLM-large con cabezas de rol, tipo de campo y relación, entrenados con 13 conjuntos públicos (XFUND en 7 idiomas, FUNSD, CORD, WildReceipt, SROIE, FATURA y facturas de IVA chinas; 4.699 documentos de entrenamiento según la model card). El enlazado final combina las probabilidades de ambos modelos y deja primero las reglas, usando la red solo para los pares que las reglas no cubren. No se indica uso de RLHF ni DPO.

## Capacidades

- OCR sobre imágenes y PDF de documentos comerciales taiwaneses (facturas, recibos), con detección y reconocimiento PaddleOCR.
- Resolución de restricciones aritméticas y de formato para fijar importes, cantidades, precios unitarios, subtotales, IVA del 5 %, totales y su expresión en letras.
- Validación de dígitos de control de números de identificación fiscal taiwaneses.
- Capa de conocimiento de dominio: registro mercantil taiwanés, tabla de calles, compradores conocidos y análisis de fechas.
- Enlazado de claves y valores (key → value) mediante reglas y, opcionalmente, mediante LiLT y GeoLayoutLM.
- Ranking de campos fijos de核销 (reconciliación), ordenación de líneas de dirección y de nombre de comercio.
- Extracción para documentos extranjeros mediante ordenadores de rol de campo.
- No dispone de generación de texto libre, razonamiento general, código ni tool calling.

## Casos de uso

- Procesamiento automatizado de facturas y recibos taiwaneses en contabilidad: el solucionador E4 garantiza coherencia aritmética en importes e IVA antes de exportar a un ERP, lo que reduce errores de transcripción sin necesidad de un VLM.
- Validación previa al archivo de comprobantes fiscales: la comprobación del dígito de control del número de identificación fiscal y de la coincidencia entre el total y su texto en letras permite marcar documentos sospechosos antes de almacenarlos.
- Reconciliación de gastos (核销) en una plataforma de reembolsos: los rankers de campos fijos y los ordenadores de líneas de comercio y dirección extraen de forma estructurada los datos de domicilio y comercio que requieren los formularios internos.
- Digitalización de recibos para gestión de flotas o tarjetas corporativas: el pipeline procesa lotes de imágenes y PDF página a página, con la capa de conocimiento de registro mercantil para normalizar el nombre del comercio.
- Extracción estructurada de formularios y documentos no taiwaneses: los rankers de rol de campo y el enlazador aprendido (entrenado en XFUND y FUNSD) permiten obtener pares clave-valor en documentos con maquetación variada, siempre que no se requiera uso comercial.
- Integración en un flujo de auditoría documental con trazabilidad: al no usar un VLM generativo, cada valor extraído proviene de un candidato OCR concreto y de una regla verificable, lo que facilita revisar el origen de cada campo.
- Despliegue en entornos con poca GPU: la configuración por defecto (sin VLM ni LLM) y el componente neuronal opcional (unos 3 GB de GPU, 0,3–0,8 s por página, o CPU en su defecto) permiten ejecutar el pipeline en infraestructura modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe los componentes y fases del pipeline, pero no incluye métricas comparativas (precisión de campo, F1 o similares) en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible para los componentes PaddleOCR base. Para el módulo neuronal opcional `kv_neural_NEW/` (LiLT y GeoLayoutLM-large): aproximadamente 3 GB de GPU según la model card, con 0,3–0,8 s por página; puede ejecutarse en CPU con mayor latencia.
- GPU recomendadas: no se especifican. Cualquier GPU de gama media con al menos 3 GB de memoria debería cubrir el módulo neuronal opcional; la configuración por defecto sin componentes neuronales no requiere GPU dedicada.
- GPU de consumo: compatible, dado que el módulo opcional consume unos 3 GB; no es aplicable al sistema base, que es CPU-first.
- Opciones de despliegue: PaddleOCR como librería principal; el repositorio incluye una aplicación web (`webapp/app.py`, por defecto en http://127.0.0.1:8000/demo) y un flujo de descarga con `hf download`. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 0,3–0,8 s por página en GPU para el módulo neural opcional; sin datos para el resto del pipeline.

## Comparativa con modelos similares

| Aspecto | AxiomOCR E4 | AxiomOCR E5 | AxiomOCR E6 |
|---|---|---|---|
| Enfoque | Solucionador de restricciones y capa de conocimiento, sin VLM (predeterminado) | E4 más un modelo decisor H2O-Lightning-4B que elige entre candidatos | Fusión de doble lector: E4/E5 más OCRia-1 |
| Uso de modelos generativos | No | Sí (decisor 4B, solo selecciona) | Sí (segundo lector VLM) |
| Licencia | axiomocr-mixed; componentes neuronales opcionales no comerciales | No disponible | No disponible |
| Coste de cómputo | Bajo (comparte los mismos modelos PaddleOCR que E2 y E3) | Mayor (añade decisor) | Mayor (añade VLM) |

Como referencia de la misma categoría, el autor publica E1 (OCR de página completa), E1b (reconocimiento por ROI), E2 (voto multirruta) y E3 (CTC restringido con N-best), que son etapas previas de la misma tubería. No se proporcionan modelos de terceros comparables en la información disponible.

## Limitaciones y advertencias

- Orientado a documentos de Taiwán: la capa de conocimiento (registro mercantil, tabla de calles, dígito de control fiscal, IVA del 5 %) está especializada; fuera de ese contexto el valor añadido de E4 sobre las etapas previas decrece.
- Idiomas limitados a chino e inglés; no se indica soporte para otras lenguas.
- El componente neuronal opcional `kv_neural_NEW/` y `kv_linker.pkl` tienen licencia CC BY-NC-SA 4.0 o restrictiva a uso no comercial, por lo que no pueden usarse en producción comercial en su forma actual.
- La licencia general "axiomocr-mixed" remite al README del repositorio; es necesario revisar sus términos concretos antes de un despliegue comercial del paquete completo.
- Al no emplear modelos generativos, la salida se limita a los candidatos produzidos por el OCR y a lo que las reglas y la capa de conocimiento pueden deducir; si ninguna combinación satisface las restricciones, no dispone de mecanismo generativo para reconstruir el valor.
- No hay datos publicados de precisión ni de benchmarks que permitan estimar la tasa de error en campos concretos.
- El repositorio tiene 3,9 GB y 46 archivos, con varios artefactos pickle y SQLite de terceros o propios; conviene verificar las sumas SHA-256 incluidas en cada carpeta de modelo.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/WadePTCZ/AxiomOCR-E4-constraint-solver
- Código en GitHub: https://github.com/wadePTCZ/AxiomOCR
- Modelos base:
  - https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det
  - https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
  - https://huggingface.co/PaddlePaddle/ch_RepSVTR_rec
- Otras etapas del pipeline:
  - https://huggingface.co/WadePTCZ/AxiomOCR-E1-fullpage-ocr
  - https://huggingface.co/WadePTCZ/AxiomOCR-E1b-roi-rec-once
  - https://huggingface.co/WadePTCZ/AxiomOCR-E2-tta-multitrack-vote
  - https://huggingface.co/WadePTCZ/AxiomOCR-E3-charset-ctc-nbest
  - https://huggingface.co/WadePTCZ/AxiomOCR-E5-decider-h2o-lightning-4b
  - https://huggingface.co/WadePTCZ/AxiomOCR-E6-dual-reader-ocria1
- Componentes neuronales opcionales:
  - https://huggingface.co/nielsr/lilt-xlm-roberta-base
  - https://huggingface.co/SCUT-DLVCLab/lilt-infoxlm-base
  - https://github.com/AlibabaResearch/AdvancedLiterateMachinery
  - https://github.com/doc-analysis/XFUND
- Licencia: https://huggingface.co/WadePTCZ/AxiomOCR-E4-constraint-solver/blob/main/README.md
