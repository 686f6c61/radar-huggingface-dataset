# tensorwire/Inkling-2-Small-nvfp4

## Resumen

Inkling-2-Small-nvfp4 es una reempaquetado en formato Tensorwire del modelo multimodal Inkling-2-Small de Thinking Machines, orientado a tareas de imagen-a-texto (`image-text-to-text`) y conversacion. No es un modelo nuevo: mantiene la cuantizacion original de los expertos (4 bits NVFP4 en 40 capas y 8 bits MXFP8 en 8 capas) y reorganiza los pesos en un archivo por capa (48 archivos `L00000.safetensors` a `L00047.safetensors`), mas `skeleton.safetensors`, `vision.safetensors` y los ficheros de configuracion y tokenizador sin modificar.

El conjunto ocupa 391,17 GB repartidos entre codigos y escalas cuantizados (376,09 GB), tensores BF16 en bruto (11,45 GB y 1,85 GB) y tensores F32 (1,33 GB). El modelo base es `thinkingmachines/Inkling-2-Small` en la revision `885d78bfca61a7e9a498e33cfa7ad35850533b8c`.

Su relevancia es limitada a proposito: este formato solo lo carga el motor Tensorwire, no llama.cpp ni transformers ni vLLM, y ninguna version publicada de Tensorwire lo descarga todavia. La propia model card reconoce que, en pruebas con peticiones de medio millon de tokens o mas, el modelo no devolvio ninguna respuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de vision y capas de expertos (MoE, inferido por la presencia de expertos cuantizados NVFP4/MXFP8); tipo exacto no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; las pruebas del empaquetador usaron peticiones de ~500.000 tokens o mas sin exito |
| Tipos de cuantizacion | NVFP4 (4 bits) en 40 capas de expertos; MXFP8 (8 bits) en 8 capas de expertos; BF16 en cabezal de salida y matrices no expertas; F32 en normas y torre de vision |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con aplicacion de la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | safetensors por capa (48 ficheros `L*.safetensors`), `skeleton.safetensors`, `vision.safetensors` y `chain-freeze.json`; formato propietario del motor Tensorwire |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de Thinking Machines con 48 capas y un modulo de vision (torre de imagenes) separado en `vision.safetensors`. Las capas de expertos conservan la cuantizacion original del autor: 4 bits en formato NVFP4 en 40 de las 48 capas y 8 bits en formato MXFP8 en las 8 restantes, con sus escalas originales intactas. El resto de matrices, el cabezal de salida y las normas se almacenan en BF16 o F32 segun el caso. El empaquetador no reentreno ni recuantizo los codigos de los expertos; solo reorganizo el layout y ensancho quelques tensores de BF16 a F32 sin perdida.

No hay informacion sobre la composicion del dataset de entrenamiento, numero de tokens, uso de RLHF o DPO, ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). Se sabe que el modelo original incluye un draft model (`mtp.safetensors`) que **no** esta incluido en este empaquetado, lo cual afecta a posibles esquemas de decodificacion especulativa del motor.

## Capacidades

- Generacion de texto y conversacion multiturno (pipeline `image-text-to-text`, conversacional).
- Comprension de imagenes: la presencia de `vision.safetensors` confirma soporte multimodal de entrada de imagen.
- Razonamiento y codigo: no hay evidencia explicita en la model card; no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo "thinking": no disponible.
- Cuantizacion nativa NVFP4/MXFP8 en expertos, que reduce huella en memoria frente a BF16.

## Casos de uso

- **Procesamiento de documentos con imagenes en un pipeline de Tensorwire**: el modelo acepta imagen y texto como entrada y devuelve texto, por lo que puede usarse para extraer informacion de capturas, tablas o formularios en flujos internos donde el motor Tensorwire ya este desplegado. La cuantizacion NVFP4 de los expertos permite cargar un modelo de gran tamano en menos VRAM que la version BF16.
- **Asistente conversacional multimodal interno**: con plantilla de chat (`chat_template.jinja`) incluida, puede servir como backend de un chatbot que responda preguntas sobre imagenes en entornos controlados, siempre que se acepte la advertencia de que el empaquetado no tiene validacion publica frente al original.
- **Evaluacion comparativa de precision de cuantizacion**: util para equipos que investigan el impacto de NVFP4/MXFP8 frente a BF16 en modelos multimodales, comparando respuestas de este empaquetado con el original de Thinking Machines en tareas de imagen-a-texto.
- **Investigacion de layouts de memoria por capa**: al tener un fichero por capa, permite estudiar el reparto de tensores en sistemas multi-GPU. El propio empaquetador lo probo repartido en nueve tarjetas en cinco equipos, lo que ilustra su uso en despliegues distribuidos de laboratorio.
- **Pruebas de carga y latencia en motores no estandar**: sirve para validar el motor Tensorwire con modelos cuantizados a gran escala antes de migrar cargas de produccion.
- **Desarrollo de herramientas de inspeccion de pesos**: los ficheros `chain-freeze.json` y `model.safetensors.index.json` permiten construir utilidades de auditoria de tensores y verificacion de integridad (`MANIFEST.md5`) para pipelines MLOps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que las puntuaciones de benchmarks de la tarjeta original corresponden a los pesos originales con el software del autor, no a este empaquetado. Tampoco hay datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 391,17 GB en disco; el empaquetador lo ejecuto repartido en nueve tarjetas en cinco equipos (soluciones cortas) y en doce tarjetas en seis equipos (peticiones largas, sin exito). No se indica el modelo ni la VRAM de esas GPU.
- GPU recomendadas: no disponible; por el volumen del checkpoint, se requiere un despliegue multi-GPU de gama数据中心 (tipo A100/H100) para cargarlo completo, aunque la model card no lo confirma.
- Cabe en GPU de consumo: no hay datos; el tamano de 391 GB descarta en la practica cualquier tarjeta consumer individual.
- Opciones de despliegue: exclusivamente el motor Tensorwire (libreria `tensorwire`). No es compatible con llama.cpp, transformers ni vLLM; para esos entornos hay que usar el repositorio original `thinkingmachines/Inkling-2-Small`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tensorwire/Inkling-2-Small-nvfp4 | No disponible | No disponible | Apache-2.0 (+ use policy) | Solo motor Tensorwire, sin descargas publicadas |
| thinkingmachines/Inkling-2-Small (original) | No disponible | No disponible | Apache-2.0 | Repositorio HF original, compatible con transformers/vLLM |
| Otros modelos de imagen-a-texto comparables | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes para una comparativa numerica con alternativas. La unica comparativa relevante es frente al modelo base original: mismo peso cuantizado, distinto layout, y sin validacion publica de este empaquetado en tareas largas.

## Limitaciones y advertencias

- El formato es exclusivo del motor Tensorwire; transformers y vLLM no pueden cargarlo como modelo. Las `.safetensors` son legibles por cualquier lector, pero no ensamblan un modelo valido en esos frameworks.
- Ninguna version publicada de Tensorwire descarga todavia este conjunto; el empaquetador lo advierte explicitamente.
- No hay evidencia de que funcione con peticiones largas: en pruebas de ~500.000 tokens o mas no devolvio respuesta.
- Falta el draft model original (`mtp.safetensors`), lo que impide reproducir esquemas de decodificacion especulativa.
- Faltan `processor_config.json`, `hf_quant_config.json` y `tiktoken/tokenizer.model`; algunas funciones del modelo original pueden no estar disponibles.
- El motor puede mantener la cache en un formato numerico menor que el software original, lo que puede cambiar las respuestas.
- Las puntuaciones de benchmarks de la tarjeta original no son validas para este empaquetado.
- Riesgo de alucinacion, sesgos y limitaciones de idioma: los del modelo base original, que se aplican igualmente aqui, pero no estan documentados en la informacion disponible.
- La licencia Apache-2.0 no exime de cumplir la Model Acceptable Use Policy de Thinking Machines; el empaquetado incluye `USE_POLICY.txt`.
- Este empaquetado no ha sido revisado por Thinking Machines; es trabajo de Tensorwire.
- Uso comercial: permitido por Apache-2.0, sujeto a la policy anterior, pero sin garantias de calidad publicadas para este formato.

## Enlaces

- Hugging Face: https://huggingface.co/tensorwire/Inkling-2-Small-nvfp4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
