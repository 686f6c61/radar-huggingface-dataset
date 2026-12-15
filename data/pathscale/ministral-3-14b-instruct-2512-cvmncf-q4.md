# pathscale/Ministral-3-14B-Instruct-2512-CVMNCF-Q4

## Resumen

Ministral-3-14B-Instruct-2512-CVMNCF-Q4 es un checkpoint cuantizado del modelo mistralai/Ministral-3-14B-Instruct-2512, empaquetado por el usuario pathscale en el formato propietario Caveman Native Checkpoint Format (CVMNCF01) para su uso con el runtime caveman-rust. El modelo base es un transformer de 14.000 millones de parametros desarrollado por Mistral AI, orientado a instrucciones y conversacion, y este paquete redistribuye sus pesos en cuantizacion de 4 bits por valor con parametros de cuantizacion agrupados de 64 en 64 (Q4G64).

La relevancia de esta publicacion es acotada: no es un modelo nuevo ni un fine-tune, sino una conversion de formato de un modelo ya existente para un ecosistema de inferencia concreto (caveman-mn). El repositorio ocupa 8,9 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base. La model card no documenta datos de entrenamiento, idiomas, contexto ni benchmarks propios, por lo que la evaluacion tecnica depende enteramente de la ficha del modelo original de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Ministral 3 14B Instruct 2512; no se detalla en la model card) |
| Parametros totales | 14B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4G64 (4 bits por valor, grupos de 64) y Q8G64 (8 bits, grupos de 64) segun la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CVMNCF01 (Caveman Native Checkpoint Format), con cabecera magica de 8 bytes y DataBucket; tokenizer y chat template en ficheros separados |

## Arquitectura y entrenamiento

El checkpoint es una conversion de formato del modelo mistralai/Ministral-3-14B-Instruct-2512. La model card de este paquete no describe la arquitectura interna, los datos de entrenamiento, el numero de tokens vistos, la composicion del dataset ni si hubo etapas de RLHF o DPO; toda esa informacion corresponde al modelo base y no se incluye aqui. El empaquetado usa el formato CVMNCF01, que almacena los tensores en un unico binario con una cabecera magica de 8 bytes dentro de un contenedor DataBucket.

La innovacion tecnica de este repositorio es exclusivamente el esquema de cuantizacion: Q4G64 y Q8G64 codifican los pesos a 4 y 8 bits por valor respectivamente, con parametros de cuantizacion compartidos por grupos de 64 valores. El tokenizer y la plantilla de chat se distribuyen como ficheros independientes (tokenizer.json y similares). No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido en la informacion disponible.

## Capacidades

- Generacion de texto e instrucciones en el modelo base Ministral 3 14B Instruct 2512 (capacidades detalladas no disponibles en esta model card).
- Conversacion multi-turno mediante la plantilla de chat suministrada como fichero separado.
- Inferencia con pesos cuantizados a 4 bits (Q4G64) o 8 bits (Q8G64) mediante el runtime caveman-mn.
- Verificacion de integridad del paquete mediante SHA256SUMS.
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada (corresponden al modelo base y no se documentan aqui).

## Casos de uso

- Inferencia local con el runtime caveman-rust: el paquete esta disenado para ejecutarse con caveman-mn mediante el comando `caveman-mn --ckpt ministral-3-14b-instruct-q4.cvmncf --tokenizer tokenizer.json --quant --prompt "..."`, lo que permite desplegar un modelo de 14B en entornos donde se use este ecosistema concreto.
- Verificacion de integridad en pipelines de despliegue: el repositorio incluye SHA256SUMS, de modo que un pipeline de CI/CD puede comprobar la integridad del checkpoint antes de cargarlo en produccion.
- Evaluacion de cuantizacion Q4G64 frente a Q8G64: al ofrecer ambos esquemas, el paquete permite comparar calidad y huella de memoria entre 4 y 8 bits por valor con grupos de 64, un caso tipico de ajuste de precision en despliegues con VRAM limitada.
- Prototipado de asistentes conversacionales: el modelo base es un instruct de 14B y la plantilla de chat se suministra aparte, por lo que puede usarse para construir asistentes de conversacion multi-turno en entornos de desarrollo.
- Reproduccion de experimentos con modelos Mistral: al ser una conversion fiel del checkpoint original, sirve para validar que el pipeline de cuantizacion CVMNCF01 no degrada las salidas respecto al modelo base en tareas de generacion de texto.
- Integracion en herramientas de linea de comandos: el runtime caveman-mn expone una interfaz CLI con prompt directo, adecuada para scripts de generacion de texto, resumenes o extraccion de informacion en lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 8,9 GB, lo que da una cota inferior aproximada para cargar el checkpoint Q4G64 completo en memoria; el esquema Q8G64 requeriria aproximadamente el doble de espacio para los pesos.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamano del paquete (8,9 GB) es compatible con GPUs de consumo con 12 GB o mas de VRAM para la variante Q4G64, pero no se documenta soporte explicito.
- Opciones de despliegue: caveman-mn (runtime de caveman-rust) con soporte para Ministral cuantizado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| pathscale/Ministral-3-14B-Instruct-2512-CVMNCF-Q4 | 14B | no disponible | Apache 2.0 | CVMNCF01 (Q4G64) | Conversion cuantizada para caveman-rust |
| mistralai/Ministral-3-14B-Instruct-2512 | 14B | no disponible | Apache 2.0 | safetensors (modelo base) | Modelo original de Mistral AI |
| Alternativas de 14B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Este repositorio no es un modelo entrenado por pathscale, sino una conversion de formato del modelo mistralai/Ministral-3-14B-Instruct-2512; cualquier limitacion del modelo base aplica igualmente.
- La cuantizacion Q4G64 a 4 bits por valor introduce perdida de precision respecto a los pesos originales; no se documenta evaluacion de esa degradacion.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a LICENSE y NOTICE para la atribucion al proyecto upstream; es obligatorio conservar esos avisos.
- La inferencia requiere un build de caveman-mn que soporte Ministral cuantizado; no se garantiza compatibilidad con otros runtimes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publica del paquete.
- El campo `inference: false` en la model card indica que el modelo no se ejecuta mediante la inferencia gestionada de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pathscale/Ministral-3-14B-Instruct-2512-CVMNCF-Q4
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
