# OpenVINO/Phi-3-mini-4k-instruct-int4-cw-ov

## Resumen

Phi-3-mini-4k-instruct-int4-cw-ov es la version cuantizada en INT4 y convertida al formato OpenVINO IR del modelo Phi-3-mini-4k-instruct de Microsoft, publicada por el equipo de OpenVINO. El objetivo de esta ficha no es otro que ofrecer un artefacto listo para ejecutar inferencia de un LLM de 3.800 millones de parametros directamente sobre la NPU integrada en los procesadores Intel Core Ultra de ultima generacion, sin necesidad de GPU dedicada.

La cuantizacion se ha realizado con NNCF (`nncf.compress_weights`) en modo `int4_asym` con ratio 1, lo que reduce el peso del repositorio a unos 4,0 GB. El modelo mantiene la ventana de contexto de 4.096 tokens del original y la licencia MIT, lo que facilita su uso comercial y su integracion en aplicaciones de escritorio.

Su relevancia actual radica en que permite desplegar un modelo de lenguaje de calidad razonable en PC con IA integrada (Intel Core Ultra 200V, Core Ultra Series 3 y Core Series 3), un escenario de creciente interes para asistentes locales, privacidad en el dispositivo y aplicaciones ofimaticas sin conexion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-3-mini, base de Microsoft) |
| Parametros totales | 3.800 millones (aproximadamente, segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | INT4 asimetrica canal a canal (int4_asym, ratio 1) mediante NNCF |
| Idiomas soportados | no disponible en la ficha (el modelo base esta orientado principalmente a ingles) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (Intermediate Representation) |
| Tamano del repositorio | 4,0 GB |
| Runtime requerido | OpenVINO 2026.5.1 o superior |
| Plataformas NPU soportadas | Intel Core Ultra 200V, Core Ultra Series 3, Core Series 3 |
| Controlador NPU (Windows) | Intel NPU Driver 32.0.100.4023 o superior |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-3-mini-4k-instruct, un transformer decoder-only de 3.800 millones de parametros desarrollado por Microsoft. La model card de esta ficha no aporta detalles sobre el dataset de entrenamiento, el numero de tokens, ni sobre si se aplicaron tecnicas de RLHF o DPO; esa informacion corresponde al modelo original de Microsoft y no se reproduce aqui.

La innovacion tecnica de esta version concreta es la cadena de conversion y compresion: el modelo original se convierte a OpenVINO IR y se comprime con NNCF en modo `int4_asym` con ratio 1, es decir, compresion de pesos en todos los modulos lineales. La model card indica que el artefacto esta optimizado para inferencia en NPU usando compresion de pesos `INT4_SYM` canal a canal segun la guia de OpenVINO GenAI; conviene revisar la documentacion de OpenVINO para conciliar la nomenclatura entre el modo reportado por NNCF (`int4_asym`) y el modo recomendado en tiempo de ejecucion (`INT4_SYM`).

## Capacidades

- Generacion de texto en ingles con calidad propia de un modelo de 3.800 millones de parametros.
- Razonamiento de complejidad media y resolucion de problemas de matematicas basicas e intermedias.
- Generacion y comprension de codigo en lenguajes habituales (Python, JavaScript, C++, etc.).
- Instrucciones conversacionales: el modelo es la variante `instruct`, afinada para seguir instrucciones.
- Ventana de contexto de 4.096 tokens, adecuada para conversaciones multi-turno cortas o documentos breves.
- Inferencia local en NPU de Intel, sin GPU dedicada, con bajo consumo energetico.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni vision en la informacion disponible.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Asistente de escritorio sin conexion: al ejecutarse sobre la NPU de un portatil con Core Ultra, el modelo puede atender consultas y redactar texto sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Resumen y reescritura de documentos breves: con 4.096 tokens de contexto puede resumir correos, articulos o notas de reunion en aplicaciones ofimaticas integradas.
- Generacion de codigo asistida en IDE local: el modelo puede completar funciones y explicar fragmentos de codigo en un plugin de escritorio que invoque OpenVINO GenAI.
- Chatbot de atencion al cliente en kiosco o terminal: la inferencia en NPU permite desplegar un asistente conversacional en hardware de bajo consumo sin depender de servidores externos.
- Clasificacion y extraccion de informacion en pipelines de documentos: el modelo puede etiquetar o extraer campos de textos cortos en flujos automatizados de back office.
- Prototipado rapido de aplicaciones de IA generativa: al ser un artefacto OpenVINO IR listo para `LLMPipeline`, sirve para validar ideas en portatiles Intel antes de escalar a modelos mayores.
- Educacion y demos tecnicas: util para mostrar inferencia de LLM en NPU en talleres y presentaciones sobre IA en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 4,0 GB en disco; en ejecucion sobre NPU se requiere al menos esa huella de memoria del sistema, mas el overhead del runtime de OpenVINO.
- GPU recomendadas: no aplica; el artefacto esta optimizado para NPU integrada, no para GPU dedicada.
- Plataformas NPU soportadas: Intel Core Ultra 200V, Intel Core Ultra Series 3 e Intel Core Series 3.
- No cabe en GPU consumer convencional como artefacto OpenVINO IR orientado a NPU; para GPU se recomienda usar el modelo original de Microsoft en otro formato.
- Opciones de despliegue: OpenVINO GenAI (`openvino_genai.LLMPipeline` con `device="NPU"`), runtime OpenVINO 2026.5.1 o superior, descarga via `huggingface_hub.snapshot_download`.
- Controlador: en Windows, Intel NPU Driver 32.0.100.4023 o superior.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card advierte de que el rendimiento puede variar segun runtime, plataforma y controlador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma objetivo |
|---|---|---|---|---|---|
| OpenVINO/Phi-3-mini-4k-instruct-int4-cw-ov | 3.800 M | 4.096 | OpenVINO IR INT4 | MIT | NPU Intel Core Ultra |
| microsoft/Phi-3-mini-4k-instruct | 3.800 M | 4.096 | safetensors (BF16/FP16) | MIT | GPU/CPU generica |
| Phi-3-mini-128k-instruct (Microsoft) | 3.800 M | 128.000 | safetensors | MIT | GPU/CPU generica |
| Otros artefactos OpenVINO de Phi-3 (INT4/INT8) | 3.800 M | 4.096 | OpenVINO IR | MIT | CPU/GPU/NPU Intel |

La diferencia principal frente al modelo original es el formato y la cuantizacion: esta version sacrifica precision numerica (INT4) a cambio de un tamano reducido y ejecucion en NPU. Frente a la variante de 128k de contexto, esta ficha se limita a 4.096 tokens. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: al ser una cuantizacion del modelo original, hereda los sesgos de Phi-3-mini; la model card remite a la ficha original para detalles.
- Alucinacion: como todo LLM de 3.800 millones de parametros, puede generar contenido incorrecto con apariencia plausible; no debe usarse como fuente de verdad sin verificacion.
- Contexto limitado a 4.096 tokens: no es adecuado para documentos largos ni conversaciones extensas.
- Idioma: la informacion disponible no detalla los idiomas soportados; el modelo base esta orientado principalmente al ingles, por lo que el rendimiento en castellano puede ser inferior.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; consultar la ficha del modelo original para condiciones completas.
- Dependencia de hardware: el artefacto esta pensado para NPU Intel Core Ultra; fuera de esas plataformas el rendimiento o la compatibilidad pueden degradarse.
- Requisitos de runtime y controlador: OpenVINO 2026.5.1 y controlador NPU 32.0.100.4023 como minimos en Windows; versiones anteriores pueden fallar.
- Cuantizacion INT4: puede introducir perdida de precision frente al modelo en BF16, especialmente en tareas de razonamiento o matematicas.
- La model card advierte de que el comportamiento puede variar segun la configuracion de runtime, plataforma y controlador.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/Phi-3-mini-4k-instruct-int4-cw-ov
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Documentacion OpenVINO IR: https://docs.openvino.ai/2024/documentation/openvino-ir-format.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Guia de compresion de pesos OpenVINO: https://docs.openvino.ai/2024/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia con GenAI en NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai/blob/master/src/README.md
- Ejemplos de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai?tab=readme-ov-file#openvino-genai-samples
- Licencia MIT: https://choosealicense.com/licenses/mit/
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
