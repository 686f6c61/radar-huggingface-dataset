# shipyjy/qwen-image-2-1-fp16-model

## Resumen

`shipyjy/qwen-image-2-1-fp16-model` es un repositorio de pesos en formato FP16 del modelo de difusion Qwen-Image-2.1, concretamente una conversion del backbone DiT de 7,12 mil millones de parametros publicado originalmente en BF16 por Comfy-Org. No es un modelo entrenado desde cero por el autor del repositorio: se trata de un reempaquetado tecnico en un unico fichero `safetensors` de 14,23 GB, con 265 tensores, pensado para su uso en ComfyUI.

La relevancia practica del repositorio es acotada pero util: permite ejecutar el backbone DiT en GPUs sin soporte nativo de BF16 pero con tensor cores FP16, como la NVIDIA T4 (sm_75). El autor documenta una comparacion tensor a tensor contra el fichero BF16 oficial, con shapes y offsets alineados y cero diferencias salvo el tipo de dato, ademas de un SHA256 verificable.

Se trata de un modelo de generacion de imagen (difusion), no de un modelo de lenguaje, por lo que las capacidades descritas en esta ficha corresponden a sintesis de imagen y no a generacion de texto, razonamiento o tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT), backbone de Qwen-Image-2.1 |
| Parametros totales | 7.115.124.736 (7,12 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, sin ventana de contexto textual) |
| Tipos de cuantizacion | FP16 (264 tensores F16 + 1 tensor BF16 en la capa norm); el autor menciona ademas una variante oficial `int8_convrot` como alternativa |
| Idiomas soportados | no disponible |
| Licencia | other (Qwen-Image-2.1, licencia de investigacion no comercial segun la model card) |
| Formato de pesos | safetensors, fichero unico de 14.230.281.096 B (14,23 GB), 265 tensores, sin campo `__metadata__` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen-Image-2.1, un modelo de difusion con backbone DiT de 7,12 B de parametros desarrollado por el equipo Qwen. Este repositorio no aporta informacion sobre el entrenamiento original: no se detallan el numero de tokens de imagen-texto, la composicion del dataset, ni si hubo etapas de ajuste fino o preferencias. La unica informacion tecnica disponible es la relativa a la conversion de precision.

La conversion consiste en transformar 264 de los 265 tensores de BF16 a F16 y conservar un unico tensor en BF16, `512txt_in.text_norm.weight`, para evitar desbordamiento en la capa de normalizacion. Todos los nombres de tensor llevan el prefijo `512` (por ejemplo `512transformer_blocks.0.attn.to_q.weight`), lo que rompe la compatibilidad de claves con el fichero oficial de Comfy-Org, que no usa prefijo. El autor advierte de que, tras eliminar el prefijo, los 265 tensores coinciden en shape y data_offsets con el BF16 oficial, con una diferencia de 480 bytes atribuible a la longitud de la cabecera.

## Capacidades

- Generacion de imagen a partir de prompts de texto, mediante el backbone DiT de Qwen-Image-2.1.
- Ejecucion dentro de ComfyUI como modelo de difusion en la carpeta `diffusion_models/`.
- Compatibilidad teorica con GPUs sin BF16 nativo pero con tensor cores FP16 (T4, sm_75).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, soporte de agentes ni capacidades multilingues: es un modelo de difusion.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Inferencia de Qwen-Image-2.1 en NVIDIA T4: el motivo principal del repositorio es disponer de pesos FP16 para GPUs que carecen de BF16 nativo, aprovechando los tensor cores FP16 en lugar de recurrir a emulacion.
- Flujos de trabajo en ComfyUI: el fichero se carga como modelo de difusion en un grafo de ComfyUI para generar imagenes, siempre que se ajuste el nombre de las claves o se use un cargador compatible con el prefijo `512`.
- Verificacion de integridad de pesos: el SHA256 y la comparacion tensor a tensor permiten auditar que la conversion FP16 reproduce exactamente el modelo oficial BF16 antes de desplegarlo.
- Entornos de investigacion con VRAM limitada: al reducir el peso de 16 bits por parametro en BF16 a FP16 (con el mismo tamano nominal pero con soporte hardware mas extendido), facilita pruebas en infraestructura de gama media.
- Reproducibilidad de experimentos: al ser un fichero unico con hash publicado, sirve como referencia fija para comparar resultados de generacion entre distintas configuraciones de precision.
- Evaluacion de precision numerica: permite medir si la perdida de rango dinamico de FP16 frente a BF16 afecta a la calidad de las imagenes generadas en un pipeline concreto.
- Base para conversiones posteriores: al estar documentada la correspondencia exacta de tensores con el BF16 oficial, es un punto de partida para generar otras precisiones o formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de imagen (FID, CLIP score, evaluaciones humanas) ni comparaciones cuantitativas con el modelo BF16 oficial.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 14,23 GB, por lo que se necesita al menos esa cantidad de VRAM mas el espacio de activaciones y el codificador de texto del pipeline; no se proporciona una cifra exacta de VRAM total.
- GPU recomendadas: NVIDIA T4 (sm_75) es el objetivo declarado por el autor; cualquier GPU con soporte FP16 y al menos 16 GB de VRAM es candidata, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible; no se indica si cabe en RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: ComfyUI (carga como modelo de difusion); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponibles. El autor senala que el hecho de que los pesos sean FP16 no garantiza que el calculo se ejecute en FP16, ya que ComfyUI decide el dtype de computo segun `supported_inference_dtypes` de la clase del modelo, y que esto requiere medicion en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| shipyjy/qwen-image-2-1-fp16-model | 7,12 B | FP16 (1 tensor BF16) | safetensors, fichero unico, prefijo `512` | other (no comercial) | Conversion personal con verificacion tensor a tensor |
| Comfy-Org/Qwen-Image-2.1 (BF16) | 7,12 B | BF16 | safetensors | other (no comercial) | Referencia oficial en Comfy-Org, sin prefijo en las claves |
| Qwen-Image-2.1 `int8_convrot` | no disponible | INT8 | no disponible | other (no comercial) | Alternativa oficial citada por el autor como opcion mas robusta |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad de claves: los 265 tensores llevan el prefijo `512`, por lo que renombrar el fichero y colocarlo en `diffusion_models/` produce errores de missing/unexpected key en los cargadores de Comfy-Org. Es necesario usar un cargador compatible o eliminar el prefijo antes de cargar.
- Pesos FP16 no implican computo FP16: el dtype de calculo lo determina la clase del modelo en ComfyUI (`supported_inference_dtypes`), por lo que la ventaja teorica en T4 debe verificarse empiricamente.
- Licencia: el modelo original Qwen-Image-2.1 se distribuye bajo licencia de investigacion no comercial segun la model card; el repositorio es un backup personal y tecnico, y el uso comercial exige revisar los terminos originales.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre sesgos del modelo de difusion ni sobre fidelidad de las imagenes generadas.
- Ausencia de metadatos: el fichero no incluye campo `__metadata__`, lo que puede afectar a herramientas que esperan metadatos en la cabecera.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas indicados; no hay evidencia de validacion por parte de la comunidad.
- La model card esta redactada en chino y no documenta el pipeline completo (codificador de texto, VAE, scheduler) necesario para la generacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shipyjy/qwen-image-2-1-fp16-model
- Modelo oficial de referencia en Comfy-Org: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Enlace de licencia indicado en la model card: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
