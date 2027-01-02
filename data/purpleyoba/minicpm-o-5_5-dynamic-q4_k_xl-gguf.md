# PurpleYoba/MiniCPM-o-5_5-Dynamic-Q4_K_XL-GGUF

## Resumen

MiniCPM-o 5.5 Dynamic Q4_K_XL es una quantización GGUF de precisión mixta del modelo ómnium multimodal MiniCPM-o 5.5 de OpenBMB, publicada por el usuario PurpleYoba. Se distribuye en dos variantes de archivo de lenguaje: una fiel al BF16 original de OpenBMB y otra que incorpora las 53 modificaciones de tensores de Blackfrost-Research/MiniCPM-o-5_5-DERISKED, orientadas a reducir rechazos. El modelo combina visión, audio y generación de habla con un modelo de lenguaje de arquitectura MoE de 35.000 millones de parámetros totales y aproximadamente 3.000 millones de activos (35B-A3B).

El paquete está pensado para el motor llama.cpp-omni de OpenBMB: cada conjunto completo ocupa unos 25,48 GB en disco e incluye dieciséis ficheros repartidos en el GGUF de lenguaje y nueve componentes auxiliares en los subdirectorios `audio/`, `vision/`, `tts/` y `token2wav-gguf/`. La asignación de cuantización es personalizada: se reparten capas entre Q4_K y Q5_K según una métrica de reconstrucción ponderada por activaciones, con expertos compartidos en Q6_K y proyecciones densas en Q8_0. Es relevante ahora porque permite ejecutar un modelo multimodal conversacional de 35B-A3B en hardware con menos de 30 GB de memoria, aunque la publicación es muy reciente (2 de enero de 2027) y no cuenta con descargas ni validaciones de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (vision, audio, TTS) sobre transformer; cuantizacion GGUF para llama.cpp-omni |
| Parametros totales | 34.659.988.096 (~35B) |
| Parametros activos | no disponible (el autor indica 35B-A3B en la documentacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q5_K, Q6_K, Q8_0, BF16 y F32 (mixta, etiquetada Q4_K_XL) |
| Idiomas soportados | no disponibles (la calibracion menciona datos multilingues) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un sistema multimodal de la familia MiniCPM-o que integra un modelo de lenguaje de tipo MoE con módulos de vision, audio y sintetizacion de voz. En esta publicacion, los pesos del lenguaje se han cuantizado de forma independiente para cada variante: 120 stacks de expertos enrutados se distribuyen entre Q4_K y Q5_K (36 stacks en Q5_K, los 84 restantes en Q4_K), las matrices de expertos compartidos usan Q6_K, las proyecciones densas grandes y las capas de embedding/salida usan Q8_0, y determinadas matrices recurrentes alpha y beta se mantienen en BF16, con los tensores originalmente en F32 sin cambios. Los nueve ficheros auxiliares de audio, vision y TTS conservan los SHA-256 originales de OpenBMB.

El proceso de cuantizacion usa un conjunto de calibracion deliberadamente pequeño: una muestra de texto con conversacion multilingue, codigo, razonamiento breve e intercambio de herramientas, mas un pase omni con una imagen de ejemplo de OpenBMB y una pregunta hablada sintetica. Los segundos momentos de las entradas a expertos se obtienen mediante un callback en el grafo del modelo BF16 original y se suavizan con ocho observaciones agrupadas. La variable «Derisked» aplica 53 cambios de tensores en el modelo de lenguaje procedentes de Blackfrost Research para reducir rechazos; no se han evaluado tasas de rechazo ni seguridad. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes: el autor reporta embeddings de imagen activos y salida correcta en el test omni de humo.
- Comprension de audio y voz: el test omni genera ficheros WAV (23 en la variante estandar y 41 en la Derisked).
- Sintetizacion de voz (TTS) mediante los componentes `tts/` y `token2wav-gguf/`.
- Razonamiento y modo pensamiento: la documentacion menciona un modo «thinking» desactivado en los tests de texto codicioso (no se detalla la sintaxis de las etiquetas think).
- Intercambio de herramientas: la calibracion incluye un ejemplo de intercambio con herramientas (tool exchange).
- Multilingue: la calibracion incluye conversacion multilingue, aunque no se enumeran idiomas.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).

## Casos de uso

- Atencion al cliente por voz y texto: el modelo combina reconocimiento de voz, razonamiento conversacional y generacion de habla, lo que permite montar un asistente telefónico multi-turno con un único motor llama.cpp-omni.
- Descripcion y analisis de imagenes en soporte tecnico: se puede enviar una captura de pantalla o una foto de un producto y obtener explicaciones textuales o habladas.
- Accesibilidad: transcripcion de audio y respuesta sintetizada para usuarios con discapacidad visual o auditiva, aprovechando tanto la entrada de voz como la salida TTS.
- Asistentes en tiempo real: la calibracion del modelo contempla duplex timing (aunque el autor advierte que no mide su calidad), lo que orienta el uso hacia interacciones habladas de baja latencia.
- Prototipado de agentes con herramientas: el ejemplo de calibracion con intercambio de herramientas permite validar flujos de function calling en local antes de pasar a produccion.
- Procesamiento local sensible: al ser Apache-2.0 y ejecutarse con llama.cpp, resulta adecuado para entornos on-premise donde no se pueden subir imagenes o audios a la nube.
- Generacion de contenido multimodal: composicion de respuestas con texto, voz e interpretacion de imagen en una misma sesion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de validación que aporta el autor son pruebas de humo cualitativas:

| Archivo de lenguaje | Texto correcto | Imagen | Audio | Ficheros WAV | Salida omni |
|---|---:|---|---|---:|---:|
| MiniCPM-o-5_5-Dynamic-Q4_K_XL.gguf | 3/3 | True | True | 23 | 0 |
| MiniCPM-o-5_5-Derisked-Dynamic-Q4_K_XL.gguf | 3/3 | True | True | 41 | 0 |

El autor advierte explícitamente que estas pruebas no miden comprension semantica de imagen, inteligibilidad del habla, calidad de duplex timing, exito de herramientas ni rendimiento en hardware AMD, y que los benchmarks upstream corresponden a los modelos originales, no a esta cuantizacion.

## Requisitos de hardware

- Cada conjunto completo (GGUF de lenguaje + nueve ficheros auxiliares) ocupa unos 25,48 GB en disco; hay que reservar memoria de trabajo extra para la inferencia.
- El repositorio completo pesa 47,5 GB porque incluye las dos variantes de archivo de lenguaje.
- Con ~25,48 GB de pesos en Q4/Q5 mixto, se necesita una GPU con al menos 32 GB de VRAM para cargar el conjunto completo en memoria, o más si se ejecuta con soporte de contexto amplio y caches de prompt.
- GPUs candidatas: A100 40/80 GB, H100, H200, L40S 48 GB o dos RTX 4090 de 24 GB particionando capas. Una única RTX 4090 de 24 GB probablemente no basta por el tamano del conjunto; el autor no confirma cifras exactas.
- Despliegue: llama.cpp-omni en la revision probada 2bdc182e2d1525e64791101ddbd61e7c84d14b11, invocando `./build/bin/llama-omni-cli -m <archivo>.gguf --omni --o5`.
- Los expertos enrutados son «resident»: no se soporta el streaming de expertos (LES), que requiere un repack adicional. No se incluye head de borrador (draft head) opcional para decodificacion especulativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 Dynamic Q4_K_XL (este) | 34,66B totales (35B-A3B) | no disponible | Texto, imagen, audio, TTS | Apache-2.0 | GGUF en PurpleYoba, 0 descargas |
| openbmb/MiniCPM-o-5_5 (original) | 35B-A3B segun la model card | no disponible | Texto, imagen, audio, TTS | no disponible en la informacion aportada | Hugging Face, modelo upstream |
| openbmb/MiniCPM-o_5_5-gguf (BF16) | 35B-A3B segun la model card | no disponible | Texto, imagen, audio, TTS | no disponible en la informacion aportada | Hugging Face, GGUF BF16 |
| Blackfrost-Research/MiniCPM-o-5_5-DERISKED | 35B-A3B segun la model card | no disponible | Texto, imagen, audio, TTS | no disponible en la informacion aportada | Hugging Face, variante con 53 tensores modificados |

No se dispone de datos comparativos de rendimiento entre estas variantes.

## Limitaciones y advertencias

- La variante Derisked incorpora cambios orientados a reducir rechazos y puede generar salida insegura o incorrecta; las tasas de rechazo y la seguridad no han sido evaluadas.
- El autor advierte de que las pruebas de humo no miden comprension semantica de imagen, inteligibilidad de la voz, duplex timing ni exito en uso de herramientas.
- La calibracion es deliberadamente pequena (multilingue, codigo, razonamiento breve y un intercambio con herramientas), por lo que la calidad fuera de esos dominios es incierta.
- No se han comparado los resultados con otros esquemas de cuantizacion; la metrica usada mide solo reconstruccion de pesos ponderada por activaciones.
- No hay soporte de streaming de expertos (LES) ni head de borrador especulativo.
- El paquete depende de una revision concreta de llama.cpp-omni (2bdc182e2d1525e64791101ddbd61e7c84d14b11) y de mantener las rutas relativas de los subdirectorios auxiliares; no se ha validado en hardware AMD.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado el 2 de enero de 2027: se trata de una cuantizacion muy reciente sin validacion comunitaria.
- Licencia Apache-2.0 en el repositorio de la cuantizacion; conviene verificar las condiciones del modelo base original (no detalladas en la informacion disponible) antes de un uso comercial en produccion.
- No se enumeran idiomas soportados ni longitud de contexto, lo que dificulta dimensionar aplicaciones que exijan ventanas largas o cobertura idiomatica concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PurpleYoba/MiniCPM-o-5_5-Dynamic-Q4_K_XL-GGUF
- Modelo base original: https://huggingface.co/openbmb/MiniCPM-o-5_5
- GGUF BF16 de OpenBMB: https://huggingface.co/openbmb/MiniCPM-o-5_5-gguf
- Variante Derisked: https://huggingface.co/Blackfrost-Research/MiniCPM-o-5_5-DERISKED
- Motor llama.cpp-omni (revision probada): https://github.com/OpenBMB/llama.cpp-omni/tree/2bdc182e2d1525e64791101ddbd61e7c84d14b11
- Motor llama.cpp-omni (repositorio): https://github.com/OpenBMB/llama.cpp-omni
