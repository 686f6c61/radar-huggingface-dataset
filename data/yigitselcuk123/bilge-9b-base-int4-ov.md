# yigitselcuk123/Bilge-9B-base-int4-ov

## Resumen

Bilge-9B-base-int4-ov es la conversion a OpenVINO IR con cuantizacion int4 del modelo base BILGEM-AI/Bilge-9B-base, un modelo de lenguaje de 9.000 millones de parametros desarrollado por TÜBİTAK BİLGEM (Turquia). El modelo original se entrena desde cero con un enfoque "Turkish-first" sobre datos en turco, ingles, matematicas y codigo, con el objetivo de ofrecer una infraestructura abierta de IA en turco para investigadores, empresas y administraciones publicas.

Esta variante concreta, publicada por el usuario yigitselcuk123, no es un ajuste fino nuevo sino una conversion del checkpoint base a formato OpenVINO IR en precision int4, pensada para inferencia optimizada en hardware Intel (CPU, iGPU, NPU). El repositorio ocupa 6,1 GB, coherente con un modelo de 9B cuantizado a 4 bits, y conserva la naturaleza de modelo base: completa texto en lugar de seguir instrucciones de chat.

Su relevancia radica en dos factores: por un lado, es uno de los pocos modelos fundacionales de tamano medio entrenados con prioridad explicita al turco; por otro, la conversion a OpenVINO int4 facilita su despliegue en equipos sin GPU dedicada, algo poco habitual en modelos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun tags del repo); detalles exactos no disponibles |
| Parametros totales | 9B (aproximadamente 9.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (OpenVINO IR) |
| Idiomas soportados | Turco (principal), ingles (segun la model card del modelo base) |
| Licencia | Bilge Community License 1.0 (Apache 2.0 con terminos adicionales) |
| Formato de pesos | OpenVINO IR (int4); el modelo base original en safetensors |

## Arquitectura y entrenamiento

La model card del modelo base indica que Bilge-9B-Base es un modelo fundacional entrenado desde cero con datos en turco, ingles, matematicas y codigo, con un enfoque Turkish-first. Los tags del repositorio de esta conversion incluyen "qwen3", lo que sugiere que la arquitectura subyacente esta basada en la familia Qwen3, aunque la model card no detalla la arquitectura exacta ni el numero de capas, dimensiones o cabezas de atencion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; el modelo se presenta explicitamente como base (pre-trained), sin ajuste de instrucciones. La innovacion destacable de esta variante concreta es la conversion a OpenVINO IR con cuantizacion int4, que reduce el peso a 6,1 GB y permite ejecucion en CPU, iGPU o NPU de Intel mediante el runtime de OpenVINO.

## Capacidades

- Generacion de texto por continuacion (modelo base, sin plantilla de chat ni ajuste de instrucciones).
- Comprension y generacion en turco e ingles, con transferencia entre idiomas segun la model card.
- Razonamiento basico y resolucion de problemas matematicos (evaluado en GSM8K TR).
- Generacion y comprension de codigo (el entrenamiento incluye datos de codigo).
- Capacidad de inferencia en hardware Intel sin GPU dedicada gracias a la conversion OpenVINO int4.
- No dispone de modo chat, tool calling, capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think), al ser un modelo base.

## Casos de uso

- Continuacion de texto en turco para generacion de articulos, descripciones o resumenes: al ser un modelo base, se usa con prompts de continuacion; su entrenamiento Turkish-first lo hace adecuado para contenido en turco de dominio general.
- Investigacion academica en PLN turco: sirve como checkpoint de partida para ajustes finos supervisados (SFT) en tareas especificas como clasificacion, extraccion de informacion o resumen.
- Prototipado en equipos sin GPU: la version int4 de OpenVINO permite ejecutar inferencia en portatiles con CPU Intel o en dispositivos con NPU, facilitando demos y pruebas de concepto.
- Generacion asistida de codigo en entornos de desarrollo locales: el modelo puede completar fragmentos de codigo, aunque sin ajuste de instrucciones requiere prompts cuidadosamente construidos.
- Traduccion y transferencia turco-ingles: la model card declara comprension bilingue, por lo que puede emplearse en tareas de traduccion o parafraseo entre ambos idiomas tras un ajuste ligero.
- Educacion y tutoria en turco: como base para sistemas de preguntas y respuestas o explicaciones, siempre con revision humana y ajuste previo.
- Evaluacion comparativa de modelos turcos: util como referencia en benchmarks como ARC Challenge TR, HellaSwag TR o PIQA TR.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo base (Bilge-9B-Base, no de la version int4):

| Modelo | AVG | ARC Challenge TR | GSM8K TR | HellaSwag TR | PIQA TR |
|---|---|---|---|---|---|
| Bilge-9B-Base | 59,29 | 54,35 | 51,48 | 58,40 | 72,91 |
| gemma-2-9b | 58,91 | 57,00 | 51,02 | 58,04 | 69,59 |
| Qwen3-8B-Base | 58,45 | 52,90 | 66,34 | 50,51 | 64,04 |
| glm-4-9b-hf | 56,63 | 49,57 | 56,56 | 54,27 | 66,10 |

No se han publicado resultados de benchmarks especificos para la version int4 con OpenVINO en la informacion disponible; la cuantizacion a 4 bits puede degradar ligeramente estos valores.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 6,1 GB en int4 (tamano del repositorio); se recomienda al menos 8 GB de memoria disponible para margen de contexto y overhead del runtime.
- GPU recomendadas: no requiere GPU; el formato OpenVINO IR esta optimizado para CPU, iGPU y NPU de Intel (procesadores Core Ultra, Xeon, etc.). Puede ejecutarse tambien en GPU Intel Arc.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas (RTX 3060 8GB, RTX 4060, RTX 4070), aunque el formato OpenVINO esta pensado principalmente para hardware Intel.
- Opciones de despliegue: OpenVINO Runtime (Python/C++), OpenVINO GenAI, y conversion a otros formatos si se parte del modelo base original (llama.cpp, vLLM, TGI para safetensors).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AVG benchmark TR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Base (int4 OV) | 9B | no disponible | 59,29 (base) | Bilge Community 1.0 | Hugging Face |
| gemma-2-9b | 9B | no disponible en la info | 58,91 | Gemma Terms | Hugging Face |
| Qwen3-8B-Base | 8B | no disponible en la info | 58,45 | Apache 2.0 (segun Qwen) | Hugging Face |
| glm-4-9b-hf | 9B | no disponible en la info | 56,63 | GLM License | Hugging Face |

Bilge-9B-Base obtiene la mejor media en el conjunto de benchmarks turcos publicado, destacando en HellaSwag TR y PIQA TR, mientras que Qwen3-8B-Base lidera en GSM8K TR. La ventaja diferencial de esta variante es el formato OpenVINO int4 para despliegue en hardware Intel.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones de chat; requiere prompts de continuacion o un ajuste fino posterior para uso conversacional.
- Riesgo de alucinacion: la model card advierte explicitamente de que puede generar contenido inexacto, sesgado o fabricado; no debe usarse como consejo profesional, legal, financiero, medico o de seguridad sin revision humana.
- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento Turkish-first puede limitar el rendimiento en otros idiomas distintos del turco e ingles.
- Licencia: Bilge Community License 1.0 incorpora Apache 2.0 con terminos adicionales; es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de uso comercial, ya que puede haber restricciones de atribucion y nomenclatura.
- La cuantizacion int4 puede reducir la calidad respecto al modelo base en tareas sensibles a precision (matematicas, codigo).
- Longitud de contexto no documentada: no se puede asumir una ventana concreta sin verificar el modelo base.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion comunitaria de esta conversion concreta.
- El pipeline no esta definido en el repositorio, lo que puede complicar el uso directo con transformers.

## Enlaces

- Repositorio de esta conversion: https://huggingface.co/yigitselcuk123/Bilge-9B-base-int4-ov
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia y politica de marca: https://bilge.gov.tr/license
- Web del proyecto Bilge: https://bilge.gov.tr
- Contacto: bilge@tubitak.gov.tr
