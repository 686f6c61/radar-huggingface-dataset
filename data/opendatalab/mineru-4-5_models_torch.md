# opendatalab/MinerU-4.5_models_torch

## Resumen

MinerU-4.5_models_torch es un paquete de modelos locales publicado por opendatalab para el parseo de documentos PDF e imagenes con el backend `torch` de MinerU en su version 4.5. No es un modelo generativo de lenguaje, sino un conjunto coordinado de modelos especializados que cubren las etapas clasicas de un pipeline de document parsing: deteccion de layout, deteccion y reconocimiento de texto OCR, deteccion de sellos, extraccion de estructura de tablas y reconocimiento de formulas matematicas.

El bundle integra PP-DocLayoutV4 para layout, PP-OCRv6 (Tiny Det para texto de cuerpo, Small Det para tablas y Small Rec para reconocimiento), PP-OCRv4 Seal Det para sellos, UNet y LynxTSR para estructura de tablas, y PP-FormulaNet Plus-M para formulas. Los pesos de PP-FormulaNet Plus-M y su tokenizer se mantienen sin cambios respecto al bundle de MinerU 4 Torch.

Su relevancia radica en que permite ejecutar de forma local y reproducible la totalidad del pipeline de extraccion de documentos (incluyendo tablas y formulas) sin depender de servicios en la nube, con verificacion de hashes mediante `mineru-kit` y distribucion bajo licencia Apache 2.0, si bien algunos componentes conservan sus propias licencias y atribuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de modelos especializados: detector de layout (PP-DocLayoutV4), detectores y reconocedor OCR (PP-OCRv6 / PP-OCRv4 Seal Det), UNet y LynxTSR para tablas, PP-FormulaNet Plus-M para formulas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; formatos de pesos: ONNX y safetensors, ademas de pesos PyTorch (`.pth`) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (con licencias y atribuciones propias para componentes como LynxTSR) |
| Formato de pesos | ONNX, safetensors y `.pth` (PyTorch); tamano del repo 0,9 GB |

## Arquitectura y entrenamiento

El paquete no corresponde a un unico transformer, sino a una orquestacion de modelos por tarea. El layout se resuelve con PP-DocLayoutV4; la deteccion de texto con PP-OCRv6 Tiny Det (cuerpo) y Small Det (tablas); la deteccion de sellos con PP-OCRv4 Seal Det; el reconocimiento de texto con PP-OCRv6 Small Rec; la estructura de tablas con UNet y LynxTSR; y el reconocimiento de formulas con PP-FormulaNet Plus-M.

La model card no proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia composicion del pipeline. Los pesos de PP-FormulaNet Plus-M y su tokenizer son identicos a los del bundle MinerU 4 Torch, lo que indica continuidad en ese componente entre versiones.

## Capacidades

- Deteccion de layout de pagina (PP-DocLayoutV4) para segmentar regiones de un PDF o imagen.
- Deteccion de texto OCR con modelos diferenciados para cuerpo de texto y tablas.
- Reconocimiento de texto OCR (PP-OCRv6 Small Rec).
- Deteccion de sellos (PP-OCRv4 Seal Det).
- Extraccion de estructura de tablas mediante UNet y LynxTSR.
- Reconocimiento de formulas matematicas con PP-FormulaNet Plus-M.
- Ejecucion local con backend `torch`, sin dependencia de APIs externas.
- Verificacion de integridad de pesos mediante `mineru-kit models verify` y hashes en `manifest.json`.
- Soporte de descarga desde Hugging Face y ModelScope.

## Casos de uso

- Digitalizacion masiva de PDFs corporativos: el bundle permite extraer texto, layout y estructura de tablas de forma local, evitando enviar documentos sensibles a servicios en la nube.
- Extraccion de tablas financieras o tecnicas: el uso combinado de PP-OCRv6 Small Det, UNet y LynxTSR esta disenado para reconstruir la estructura de tablas, algo critico en informes contables o datasheets.
- Procesamiento de articulos cientificos: PP-FormulaNet Plus-M reconoce formulas matematicas, lo que facilita convertir papers en texto estructurado con LaTeX.
- Automatizacion de archivo documental: la deteccion de sellos con PP-OCRv4 Seal Det permite identificar documentos validados o sellados en flujos de gestion documental.
- Pipeline de RAG sobre documentos: al producir representaciones estructuradas (texto, tablas, formulas), el bundle alimenta bases vectoriales para busqueda y recuperacion.
- Procesamiento offline en entornos regulados: al ejecutarse con `mineru-kit` y backend `torch` local, encaja en entornos sin salida a internet o con requisitos de soberania de datos.
- Integracion en herramientas de conversion documental: clientes que necesiten compatibilidad con MinerU 4.5 pueden descargar y verificar los modelos mediante la CLI oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el tamano total del repo es de 0,9 GB, lo que sugiere un consumo moderado en GPU, pero no se detalla.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; el backend `torch` y el tamano del bundle son compatibles con GPUs de gama media, pero no hay datos oficiales.
- Opciones de despliegue: `mineru-kit` con backend `torch`; descarga desde Hugging Face o ModelScope; verificacion con `mineru-kit models verify`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MinerU-4.5_models_torch | Bundle de document parsing (layout, OCR, tablas, formulas) | no disponible | no aplica | Apache 2.0 (con componentes con licencias propias) | Hugging Face, ModelScope |
| MinerU-4_models_torch | Bundle anterior de document parsing | no disponible | no aplica | Apache 2.0 | Hugging Face |
| Otros pipelines OCR/tablas | no disponible | no disponible | no aplica | no disponible | no disponible |

La comparativa mas directa es con el bundle MinerU 4 Torch, del que hereda los pesos de PP-FormulaNet Plus-M sin cambios; el resto de componentes se actualizan a versiones PP-DocLayoutV4, PP-OCRv6 y PP-OCRv4 Seal Det.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones; su uso esta restringido a tareas de parseo documental.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- Riesgo de errores de OCR en documentos de baja calidad, manuscritos o idiomas no cubiertos; los idiomas soportados no estan disponibles.
- La licencia global es Apache 2.0, pero componentes como LynxTSR conservan sus propias licencias y atribuciones (ver `Table/LynxTSR/NOTICE` y `Table/LynxTSR/LICENSE`); es necesario revisarlas antes de uso comercial.
- Clientes anteriores de MinerU deben seguir usando MinerU 4; la compatibilidad con versiones previas no esta garantizada.
- No hay datos publicados de latencia, throughput ni requisitos de VRAM, por lo que el dimensionamiento en produccion requiere pruebas propias.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una publicacion muy reciente o poco difundida.

## Enlaces

- Hugging Face: https://huggingface.co/opendatalab/MinerU-4.5_models_torch
- ModelScope: https://modelscope.cn/models/OpenDataLab/MinerU-4.5_models_torch
- Documentacion de configuracion de modelos de MinerU: https://opendatalab.github.io/MinerU/usage/model_source/
- Bundle anterior MinerU 4: https://huggingface.co/opendatalab/MinerU-4_models_torch
- Hashes de ficheros: `manifest.json` (en el repositorio)
- Aviso y licencia de LynxTSR: `Table/LynxTSR/NOTICE` y `Table/LynxTSR/LICENSE` (en el repositorio)
