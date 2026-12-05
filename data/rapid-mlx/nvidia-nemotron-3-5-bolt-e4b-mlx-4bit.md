# rapid-mlx/NVIDIA-Nemotron-3.5-Bolt-E4B-MLX-4bit

## Resumen

NVIDIA Nemotron 3.5 Bolt E4B es un modelo de lenguaje de texto desarrollado por NVIDIA, distribuido originalmente en precisión BF16 bajo el identificador `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`. La ficha que nos ocupa corresponde a una conversión comunitaria realizada por Rapid-MLX a formato MLX con cuantización afín de 4 bits y tamaño de grupo 64, pensada para ejecución en Apple Silicon. El modelo deriva de la familia Google Gemma 4 (etiqueta `gemma4` en Hugging Face) y conserva el tokenizador, la plantilla de chat y la configuración de generación del modelo fuente.

El artefacto tiene 7.463.013.418 parámetros reales según los tensores safetensors y un repositorio de 4,2 GB, coherente con una cuantización de 4 bits. La ventana de contexto declarada es de 65.536 tokens. La conversión excluye los tensores de visión y audio, así como un componente auxiliar de KV compartida congelado que no se utiliza, de modo que el resultado es un modelo estrictamente de texto. Tampoco incluye el borrador DFlash para decodificación especulativa.

Su relevancia práctica es doble: por un lado, permite ejecutar un modelo de la familia Nemotron en un Mac con Apple Silicon mediante la librería MLX y el servidor compatible con OpenAI y Anthropic de Rapid-MLX; por otro, al estar cualificado para chat, tool calling y controles explícitos de razonamiento, sirve como banco de pruebas local para agentes y automatizaciones sin depender de infraestructura GPU en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Google Gemma 4 (etiqueta `gemma4`); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 7.463.013.418 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | 4 bits afín (affine), grupo de 64; el modelo base esta en BF16 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (modelo); el modelo base Google Gemma 4 subyacente usa Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de su ascendencia: el modelo base es Gemma 4 de Google, y la conversion conserva tokenizador, plantilla de chat y configuracion de generacion. No se especifican el numero de capas, la dimension oculta, el tipo de atencion ni si emplea mezcla de expertos; el nombre "E4B" sugiere una variante de eficiencia dentro de la familia Nemotron, pero no hay datos que lo confirmen. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del corpus ni si hubo etapas de RLHF o DPO.

La innovacion tecnica relevante en este artefacto es la propia conversion: cuantizacion afín de 4 bits con grupo de 64 realizada con mlx-lm 0.31.3 y MLX 0.32.4 sobre GPU, preservando la configuracion del modelo fuente y eliminando tensores no necesarios (vision, audio y el sidecar de KV compartida congelado). La model card menciona que no se incluye el borrador DFlash, lo que implica que el modelo fuente contempla decodificacion especulativa pero esta conversion no la incorpora.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat preservada del modelo original.
- Tool calling y function calling, segun la model card.
- Controles explicitos de razonamiento (modo thinking), mediante etiquetas think.
- Razonamiento multi-paso orientado a agentes, gracias a la ventana de 65.536 tokens.
- Integracion con servidores compatibles con las APIs de OpenAI y Anthropic a traves de `rapid-mlx serve`.
- Ejecucion local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- Capacidades de vision y audio: no disponibles en esta conversion (tensores excluidos).
- Cobertura multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de terminal para desarrollo: `rapid-mlx chat nemotron-3.5-bolt-e4b` levanta una sesion interactiva en un Mac con Apple Silicon, util para consultas de codigo y explicaciones tecnicas sin salir del entorno local.
- Agente de codigo integrado en el IDE: al exponer un servidor compatible con OpenAI y Anthropic, el modelo puede conectarse a clientes de coding agents que esperan esos protocolos, manteniendo el contexto de un repositorio de hasta 65.536 tokens.
- Automatizacion de tool calling en pipelines internos: la cualificacion explicita para function calling permite orquestar llamadas a APIs internas (consulta de bases de datos, ticketing, despliegues) desde un servicio local.
- Prototipado de agentes multi-paso: la ventana de contexto larga y el modo thinking permiten encadenar razonamiento, llamadas a herramientas y verificacion de resultados en una sola sesion, util para pruebas de concepto antes de migrar a infraestructura GPU.
- Procesamiento de documentos largos en local: resumen, extraccion de entidades y preguntas sobre contratos o informes de decenas de miles de tokens, sin enviar datos a servicios externos.
- Evaluacion comparativa de cuantizaciones: al ser una conversion 4-bit de un BF16 conocido, sirve para medir la perdida de calidad frente al original en tareas de chat y tool calling sobre hardware de consumo.
- Docencia y experimentacion con MLX: un modelo de 7,5 mil millones de parametros en 4,2 GB es manejable en portatiles Apple para talleres sobre inferencia local y cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 4,2 GB en pesos de 4 bits; en la practica conviene reservar entre 6 y 8 GB para pesos, cache KV y overhead del runtime, dependiendo de la longitud de contexto utilizada.
- La cache KV crece con el contexto: a 65.536 tokens la huella adicional puede ser significativa, por lo que en equipos con 8 GB de memoria unificada conviene limitar la longitud de contexto.
- GPU recomendadas: el artefacto esta pensado para Apple Silicon (MLX); no se documentan requisitos para CUDA. Para el modelo base BF16 en GPU NVIDIA harian falta aproximadamente 15 GB solo en pesos, mas cache, lo que situa el minimo practico en una A100 40 GB o una RTX 4090 24 GB con contexto moderado.
- Cabe en GPU de consumo en su version MLX 4 bits: Mac con chip M1 o superior y al menos 8 GB de memoria unificada; 16 GB o mas es recomendable para contextos largos.
- Opciones de despliegue: Rapid-MLX 0.16.9 o superior (`rapid-mlx chat` y `rapid-mlx serve`), con servidor compatible con OpenAI y Anthropic. Para el modelo base BF16 serian necesarios otros runtimes (vLLM, TGI, llama.cpp), no documentados en esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Bolt E4B MLX 4-bit (este) | 7.463.013.418 | 65.536 | MLX safetensors 4-bit | OpenMDW 1.1 | Hugging Face, 314 descargas |
| NVIDIA Nemotron 3.5 Bolt E4B BF16 (modelo base) | no disponible | no disponible | safetensors BF16 | OpenMDW 1.1 | Hugging Face (nvidia) |
| Google Gemma 4 (modelo subyacente) | no disponible | no disponible | no disponible | Apache 2.0 | no disponible en la informacion |

No se dispone de datos de rendimiento comparado entre estas variantes ni de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion comunitaria de terceros (Rapid-MLX), no una publicacion oficial de NVIDIA; la calidad de la cuantizacion 4-bit puede degradar tareas sensibles, especialmente razonamiento matematico y tool calling complejo.
- Solo texto: los tensores de vision y audio fueron excluidos, por lo que no admite entradas multimodales.
- No incluye el borrador DFlash, de modo que no se beneficia de decodificacion especulativa en esta version.
- El sidecar de KV compartida congelado fue eliminado; cualquier funcionalidad que dependiera de el en el modelo original no estara disponible.
- Idiomas soportados no documentados: no hay garantia de calidad fuera del ingles u otros idiomas no declarados.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta conversion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia OpenMDW 1.1 para el modelo y Apache 2.0 para la base Gemma 4; es necesario revisar ambos textos antes de un uso comercial, ya que la model card remite a LICENSE.txt y LICENSE-BASE.txt.
- Dependencia de Rapid-MLX 0.16.9 o superior y de mlx-lm 0.31.3 / MLX 0.32.4 para reproducir el entorno de conversion; versiones distintas pueden alterar el comportamiento numerico.
- Sin datos de benchmarks ni de throughput: no es posible estimar de antemano la calidad en produccion frente al modelo BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rapid-mlx/NVIDIA-Nemotron-3.5-Bolt-E4B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio Rapid-MLX: https://github.com/raullenchai/Rapid-MLX
- Instalador Rapid-MLX: https://rapidmlx.com/install.sh
