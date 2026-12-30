# odomcl22/Bonsai-V21-Compass-GGUF

## Resumen

Bonsai-V21-Compass-GGUF es una modificacion comunitaria experimental y sin entrenamiento (training-free) del modelo ternary Bonsai 2.5 27B de Prism ML. El autor, odomcl22, parte de la version V20 Balance y realiza 59.422 intercambios de valores ternarios con signo (incluido el cero) que alteran 118.844 entradas de la proyeccion down de la feed-forward final y de las cuatro filas de salida correspondientes a las letras A a D. Con ello busca un sesgo hacia la opcion A en preguntas de opcion multiple, manteniendo escala, recuento de signos y norma de cada grupo.

El repositorio publica un unico GGUF PTQ1_0 de pesos ternarios para generacion de texto local y un proyector de imagen opcional (Bonsai-2.5-V11-mmproj-Q4_1.gguf) para capacidades multimodales. El checkpoint de investigacion compacto tiene 26.266.852.864 parametros en 64 capas y ocupa 5.450.437.280 bytes; al expandir los codigos de escala y rellenar con ceros las matrices de la feed-forward mas estrechas se obtiene el modelo de lenguaje de 5.946.820.960 bytes que se distribuye, al que se suma un proyector de 314.914.016 bytes. El modelo esta bajo licencia Apache 2.0 y es relevante como ejemplo de experimentacion sobre cuantizacion ternaria extrema y de evaluacion controlada de sesgos posicionales en modelos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos ternarios (PTQ1_0), 64 capas; proyector multimodal opcional |
| Parametros totales | 26.895.998.464 (metadatos del Hub); checkpoint de investigacion: 26.266.852.864 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los scripts de ejemplo usan `-c 1024`) |
| Tipos de cuantizacion | PTQ1_0 (ternaria) para el modelo de lenguaje; Q4_1 para el proyector de imagen |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico `Bonsai-V21-Compass-PTQ1_0.gguf` de 5.946.820.960 bytes + `Bonsai-2.5-V11-mmproj-Q4_1.gguf` de 314.914.016 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ternary de Prism ML: un transformer de 64 capas con pesos cuantizados a ternario (PTQ1_0) que requieren codigos de escala y soporte de transformada de Hadamard en el runtime. No hay entrenamiento adicional: la modificacion consiste en 118.844 ediciones de entradas ternarias (59.422 intercambios) en la proyeccion down de la feed-forward final y en las cuatro filas de salida para las letras A-D. Cada intercambio conserva la escala, el recuento de signos y la norma del grupo afectado, de modo que la perturbacion es local y de norma controlada.

El GGUF distribuido no es identico al checkpoint de investigacion: expande los codigos de escala y rellena con ceros las matrices de la feed-forward mas estrechas para el runtime de Prism, con lo que el archivo pasa de 5.450.437.280 a 5.946.820.960 bytes. La evaluacion publicada se realizo sin embargo sobre los checkpoints compactos, no sobre la representacion expandida. No se dispone de datos de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto en local con pesos ternarios de muy baja huella de memoria.
- Capacidades multimodales opcionales (lectura de imagenes) mediante el proyector Q4_1 y `llama-mtmd-cli`.
- Conversacion multi-turno: etiqueta `conversational`, compatible con plantilla ChatML en los ejemplos del autor.
- Funcionamiento sin conexion (`--offline`) y modo razonamiento desactivable (`--reasoning off`).
- Razonamiento, codigo e instrucciones en medida limitada: el autor reporta 7/10 en codigo, 4/11 en razonamiento y 7/11 en seguimiento de instrucciones sobre 32 prompts.
- Tool calling y function calling: no disponible segun la informacion proporcionada.
- Soporte explicito de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Vision: si, mediante el proyector multimodal, con 36-144 tokens de imagen en los ejemplos.

## Casos de uso

- Evaluacion de sesgos posicionales: replicar el estudio de orden de respuestas (24 preguntas en cuatro presentaciones) para medir hasta que punto un ajuste ternario de 118.844 entradas desplaza la preferencia hacia la opcion A.
- Investigacion sobre cuantizacion ternaria: comparar el checkpoint compacto de 5.450.437.280 bytes con la representacion expandida de 5.946.820.960 bytes para analizar el coste de portabilidad en runtime.
- Despliegue local en equipos modestos: un modelo de 26.895.998.464 parametros en un GGUF de 5,95 GB permite inferencia de texto en CPU o GPU consumer usando el fork de llama.cpp de Prism.
- Descripcion de imagenes sencilla: con `Bonsai-2.5-V11-mmproj-Q4_1.gguf`, `llama-mtmd-cli` y 36-144 tokens de imagen se pueden contestar preguntas basicas sobre una fotografia local (por ejemplo, nombrar un color).
- Pruebas de regresion de codigo: el autor reporta 7/10 en 10 prompts de programacion, por lo que sirve como banco de pruebas de pequenos parches o generacion de fragmentos en un entorno controlado.
- Analisis de robustez de instrucciones: los 7/11 en seguimiento de instrucciones frente a 4/11 de Bonsai original permiten estudiar si las ediciones ternarias mejoran de forma consistente o solo en prompts concretos.
- Linea base experimental en pipelines de investigacion: el repositorio incluye verificacion SHA256 (`SHA256SUMS`), `test-text.sh` (que espera la respuesta 5 a "2 + 3") y un `audit.json` de pesos, utiles para reproducibilidad.

## Benchmarks y rendimiento

| Prueba | Compass V21 | V20 Balance | Bonsai original |
|---|---|---|---|
| Orden de respuestas (24 preguntas, correctas en las 4 presentaciones) | 9/24 | 7/24 | 7/24 |
| Respuestas cortas completadas | 25/48 | 25/48 | 23/48 |
| Codigo (32 prompts) | 7/10 | no disponible | 7/10 |
| Razonamiento (32 prompts) | 4/11 | no disponible | 4/11 |
| Seguimiento de instrucciones (32 prompts) | 7/11 | no disponible | 4/11 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los resultados anteriores corresponden a los checkpoints compactos en un estudio local del autor, no al GGUF expandido, y el propio autor senala que no alcanzan una mejora del 15 % en todos los dominios.

## Requisitos de hardware

- VRAM estimada: el archivo de lenguaje ocupa 5,95 GB y el proyector 0,31 GB, por lo que la inferencia requiere al menos unos 6,3 GB en disco y, en modo CPU con `--device none -ngl 0`, no necesita GPU.
- GPU recomendadas: no disponibles. El ejemplo rapido del autor usa CPU con 4 hilos y contexto de 1024 tokens (`-t 4 -c 1024`).
- Encaje en GPU consumer: cabe en tarjetas con 8 GB o mas por el tamano del GGUF, aunque no hay datos publicados de VRAM real ni de offload verificado.
- Opciones de despliegue: fork de llama.cpp de Prism ML (rama `prism-b12368-cefef7c`) con soporte de PTQ1_0 y Hadamard; binarios `llama-cli`, `llama-completion` y `llama-mtmd-cli`. No se mencionan vLLM, Ollama ni TGI.
- Compilacion local: en macOS se compila con CMake y `-DGGML_METAL=OFF -DLLAMA_BUILD_TOOLS=ON`, lo que indica que el ejemplo no usa aceleracion Metal.
- Latencia y throughput: no disponibles.
- Opciones destacadas del runtime: `--offline --no-warmup --fit off` para el modelo de texto y `--no-mmproj-offload --image-min-tokens 36 --image-max-tokens 144` para multimodal.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Resultado (32 prompts: codigo / razonamiento / instrucciones) |
|---|---|---|---|---|---|
| Bonsai-V21-Compass | 26.895.998.464 | GGUF PTQ1_0 | no disponible | Apache 2.0 | 7/10 / 4/11 / 7/11 |
| Bonsai 2.5 27B original (prism-ml/Ternary-Bonsai-2.5-27B-GGUF) | no disponible | GGUF ternary | no disponible | Apache 2.0 | 7/10 / 4/11 / 4/11 |
| V20 Balance (predecesor en el linaje del autor) | 26.266.852.864 (checkpoint compacto) | checkpoint compacto | no disponible | Apache 2.0 | no disponible / no disponible / no disponible (25/48 en respuestas cortas) |

No se dispone de alternativas externas comparables con datos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un experimento training-free y los propios resultados no alcanzan la mejora del 15 % en todos los dominios; los datos provienen de un estudio local del autor con 24 y 32 prompts.
- Las ediciones afectan de forma intencionada a las cuatro filas de salida de las letras A-D, lo que introduce un sesgo hacia respuestas en opcion A; no es recomendable para evaluacion libre de opcion multiple.
- La evaluacion se hizo sobre los checkpoints compactos, no sobre el GGUF expandido que se distribuye, por lo que las cifras pueden no trasladarse directamente.
- Las dimensiones de salida y de la feed-forward se rellenan con ceros para el runtime de Prism: solo es portable con ese fork (rama `prism-b12368-cefef7c`); otros runtimes GGUF genericos no tienen soporte PTQ1_0 ni Hadamard.
- Idiomas soportados no declarados; no hay datos de calidad multilingue.
- Longitud de contexto no documentada; los ejemplos usan 1024 tokens.
- Proyecto recien publicado (creado el 2026-12-29) con 0 descargas y 0 likes: sin validacion externa.
- Riesgo de alucinacion no medido en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE.txt del upstream segun la attribution del propio repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/odomcl22/Bonsai-V21-Compass-GGUF
- Modelo upstream: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- GitHub del proyecto: https://github.com/odomcl22/bonsai-v21-compass
- Prerelease v21.0.0-test.1: https://github.com/odomcl22/bonsai-v21-compass/releases/tag/v21.0.0-test.1
- Auditoria de pesos (audit.json): https://github.com/odomcl22/bonsai-v21-compass/blob/v21.0.0-test.1/audit.json
- Script de exportacion (export_v21.py): https://github.com/odomcl22/bonsai-v21-compass/blob/v21.0.0-test.1/export_v21.py
- Binarios de llama.cpp de Prism (prism-b12368-cefef7c): https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12368-cefef7c
- Repositorio de llama.cpp de Prism: https://github.com/PrismML-Eng/llama.cpp
