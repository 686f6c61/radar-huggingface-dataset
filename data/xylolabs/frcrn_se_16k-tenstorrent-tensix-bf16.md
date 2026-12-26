# Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix-BF16

## Resumen

FRCRN_SE_16K-Tenstorrent-Tensix-BF16 es una conversion de pesos del modelo de mejora de voz y supresion de ruido alibabasglab/FRCRN_SE_16K, empaquetados en bfloat16 y plegados para su ejecucion en aceleradores Tenstorrent de arquitectura Tensix (Wormhole y Blackhole) mediante la pila ttnn. Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

El modelo resuelve un problema clasico de audio-to-audio: estimar una mascara compleja sobre el espectro de una senal de entrada a 16 kHz para separar voz de ruido, con una FFT de 640 puntos y un salto de 320 muestras. El checkpoint proporcionado contiene unicamente los pesos: la implementacion consumidora debe aportar el enmarcado, la normalizacion, la aplicacion de la mascara y la sintesis. La entrada es un espectro complejo normalizado de forma [1, 2, 321, 51] y la salida es la mascara compleja tanh(u1) + tanh(u2) en el mismo formato real/imaginario.

Es relevante ahora por dos motivos: permite ejecutar mejora de voz sobre NPUs Tenstorrent sin acceder al checkpoint original en PyTorch, y publica una comparacion numerica que cuantifica la perdida de calidad respecto al modelo original (27,87 dB de SNR de mascara y 39,12 dB de espectro mejorado en espectros normalizados de validacion en CPU). El repositorio ocupa 0,05 GB y tiene 25 descargas en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FRCRN (red convolucional recurrente con mascara compleja; familia base FRCRN_SE_16K) |
| Parametros totales | no disponible (el recuento sin verificar no debe usarse para inferir tamano) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (audio-to-audio; FFT de 640 puntos, salto de 320 muestras, 16 kHz) |
| Tipos de cuantizacion | bfloat16 (BF16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (carpeta `bf16/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es FRCRN_SE_16K, un modelo de mejora de voz de Alibaba que opera sobre el dominio espectral: recibe un espectro complejo normalizado [1, 2, 321, 51] para audio a 16 kHz con FFT de 640 puntos y salto de 320 muestras, y devuelve una mascara compleja calculada como tanh(u1) + tanh(u2) con el mismo empaquetado real/imaginario. Los tensores conservan nombres como `u1.enc.0.weight`, lo que indica que la estructura de red original se mantiene en el volcado de pesos.

No hay informacion disponible sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas de ajuste como RLHF o DPO; el modelo base es un estimador de mascara supervisado, no un modelo de lenguaje. La innovacion tecnica de esta publicacion es el proceso de conversion: los pesos se pliegan y almacenan en bfloat16 para NPUs Tensix, y el repositorio incluye el script `convert_frcrn.py` bajo Apache-2.0 junto con un fichero `NOTICE` que identifica el repositorio y la revision originales y los cambios realizados.

## Capacidades

- Mejora de voz en audio de 16 kHz mediante estimacion de mascara compleja en el dominio de la frecuencia.
- Supresion de ruido a partir de espectros complejos normalizados.
- Salida de mascara compleja utilizable para reconstruir el espectro mejorado y sintetizar la forma de onda.
- Ejecucion de los pesos en aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn.
- Lectura directa de tensores individuales con la libreria safetensors.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo think.
- No se documenta soporte multilingue ni de idiomas concretos.

## Casos de uso

- Limpieza de grabaciones de llamadas: aplicar la mascara estimada sobre el espectro de una llamada de voz a 16 kHz permite reducir ruido de fondo antes de transcribirla o archivarla, con la ventaja de que la carga de inferencia puede descargarse a una NPU Tensix.
- Preprocesado para ASR en produccion: insertar el modelo como etapa anterior a un sistema de reconocimiento de voz para mejorar la relacion senal-ruido de la entrada; la interfaz de espectro complejo permite reutilizar el enmarcado ya existente en el pipeline de audio.
- Videollamadas y voz sobre IP en dispositivos con NPU: desplegar la supresion de ruido en hardware Tenstorrent Wormhole o Blackhole donde no se desea cargar un runtime PyTorch completo.
- Investigacion en aceleradores: usar el checkpoint como banco de pruebas para validar kernels ttnn de operaciones espectrales, dado que los pesos BF16 ocupan solo 0,05 GB y permiten iterar rapido.
- Prototipado de auriculares o microfonos con procesado en el borde: el formato BF16 y el tamano reducido del repositorio facilitan empaquetar el modelo en imagenes de dispositivos con memoria limitada.
- Evaluacion comparativa de cuantizacion: el propio autor publica metricas de SNR frente al modelo original, de modo que el checkpoint sirve para medir el coste de la conversion a BF16 en tareas de mejora de voz.
- Transcripcion de reuniones grabadas con ruido ambiental: combinado con un VAD previo, el modelo reduce el ruido estacionario antes de pasar el audio a un motor de transcripcion.

## Benchmarks y rendimiento

Los unicos datos numericos publicados son las comparaciones de SNR de mascara y de espectro mejorado frente al modelo original, medidas en CPU:

| Metrica | Mascara (SNR) | Espectro mejorado (SNR) |
|---|---|---|
| Espectros normalizados de validacion | 27,87 dB | 39,12 dB |
| Espectros sinteticos | 17,46 dB | 17,66 dB |

No se han publicado resultados de benchmarks estandar (por ejemplo, MMLU, HumanEval o GSM8K) en la informacion disponible; no aplican a un modelo audio-to-audio.

## Requisitos de hardware

- El repositorio de pesos ocupa 0,05 GB en BF16, por lo que el checkpoint cabe holgadamente en cualquier GPU de consumo; el cuello de botella es el runtime, no la memoria.
- GPU recomendadas: no disponible; el destino principal son NPUs Tenstorrent Wormhole y Blackhole con la pila ttnn. No se documentan requisitos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos unos cientos de MB libres, siempre que se disponga de una implementacion que aporte enmarcado, normalizacion, aplicacion de mascara y sintesis.
- Opciones de despliegue: ttnn sobre Tenstorrent (ruta oficial documentada), lectura de tensores con safetensors y carga en PyTorch en CPU o GPU para la parte numerica de referencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / dominio | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix-BF16 | no disponible | Audio 16 kHz, FFT 640, salto 320 | SNR 27,87/39,12 dB (validacion) y 17,46/17,66 dB (sintetico) | Apache-2.0 | Hugging Face, 25 descargas |
| alibabasglab/FRCRN_SE_16K | no disponible | Audio 16 kHz, mismo esquema espectral | Modelo de referencia original | Apache-2.0 | Hugging Face |
| Otras variantes de FRCRN_SE_16K para otros backends | no disponible | Audio 16 kHz | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El checkpoint solo contiene pesos: sin una implementacion que realice el enmarcado, la normalizacion, la aplicacion de la mascara y la sintesis, el modelo no produce audio por si solo.
- Los pesos estan plegados y en BF16 para Tensix; no se garantiza que carguen sin adaptaciones en runtimes genericos de PyTorch o en GPUs convencionales.
- Las metricas de calidad publicadas se obtuvieron en CPU sobre espectros normalizados y sinteticos, no sobre audio real de produccion; el rendimiento en condiciones reales de ruido no esta documentado.
- No hay informacion sobre sesgos, comportamiento con acentos, idiomas o tipos de ruido concretos.
- Riesgo de artefactos musicales o de sobre-supresion propios de los estimadores de mascara en el dominio espectral; no se cuantifica en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es comunitario e independiente: Tenstorrent, Tensix, Wormhole y Blackhole son marcas registradas de Tenstorrent Inc. y no hay afiliacion ni respaldo.
- El recuento de parametros del repositorio aparece sin verificar y no debe utilizarse para estimar tamano de pesos ni VRAM.
- El repositorio tiene un historial minimo (25 descargas, 0 likes), por lo que no hay evidencia comunitaria de estabilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/FRCRN_SE_16K-Tenstorrent-Tensix-BF16
- Modelo base: https://huggingface.co/alibabasglab/FRCRN_SE_16K
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/frcrn_se_16k-tenstorrent-tensix/
- Repositorio tt-metal de Tenstorrent: https://github.com/tenstorrent/tt-metal
- Repositorio de conversion (script `convert_frcrn.py`): https://github.com/XylolabsInc/tensix-bfp-gptq
