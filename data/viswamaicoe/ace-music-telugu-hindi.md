# viswamaicoe/ace-music-telugu-hindi

## Resumen

ACE Music v1 Flash (variante reducida para telugu e hindi) es un conjunto de modelos de generación de música a partir de texto (text-to-music) publicado por el usuario `viswamaicoe` en Hugging Face, derivado del sistema ACE Music v1 Flash de TimeDomain, Inc. El repositorio empaqueta una versión cuantizada y recortada del pipeline completo (modelo de lenguaje, modelo borrador, DiT y decodificador de audio), junto con reglas de romanización para letras en telugu y hindi, con el objetivo de cantar con claridad en ambos idiomas.

El problema que resuelve es doble: por un lado, reduce el coste computacional del sistema original (unos 4,5 GB frente al modelo BF16 de referencia), multiplicando por seis la velocidad de generación de tokens musicales; por otro, corrige el hecho de que ACE Music canta mal en escritura telugu y devanagari, ofreciendo un pipeline de romanización que sí funciona bien. Según la model card, en una NVIDIA GB10 el modelo de lenguaje genera unos 180 tokens musicales por segundo (frente a unos 30 del BF16 original), de modo que una canción de 3 minutos tarda menos de un minuto tras cargar los modelos.

Es relevante para desarrolladores que necesiten generar música cantada en lenguas indias con hardware moderado, aunque con restricciones de licencia importantes para uso comercial y de servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline compuesto: modelo de lenguaje (LM con MLP estrechas de 1536), modelo borrador DSpark, DiT y decodificador de audio |
| Parametros totales | No disponible (el repo ocupa 5,4 GB; el conjunto de modelos, unos 4,5 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LM en int8; DiT con pesos en 8 bits; decodificador en float16 |
| Idiomas soportados | Telugu (te) e hindi (hi); la tabla de tokens conserva latín, telugu y devanagari |
| Licencia | ACE Music v1 Flash Community License (licencia `other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no es un único modelo, sino un conjunto de componentes encadenados. El modelo de lenguaje (`models/lm-mlp1536-int8-vt/`, 1,2 GB) tiene MLP estrechas de 1536 dimensiones, cuantización int8, tabla de tokens recortada y una sola pasada de bucle; deriva de Qwen3.5-2B-Base (Apache 2.0). El modelo borrador DSpark (`models/drafter-music/`, 0,8 GB) opera solo con tokens musicales, probablemente para decodificación especulativa. El DiT (`models/dit-q8/`, 2,9 GB) lleva pesos en 8 bits y tablas de tokens del encoder recortadas. El decodificador de audio (`models/decoder-f16/`, 0,36 GB) está en float16.

La model card indica que cada cambio fue validado "de oído" frente a los modelos publicados con la misma semilla, pero no detalla el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO. Los datos de entrenamiento específicos son, por tanto, no disponibles. Además, el repositorio incluye un parche de loaders para el código fuente de ACE Music V1 Flash y scripts de romanización (`romanize/telugu.py`, `romanize/hindi.py`) con reglas documentadas en `TELUGU.md` y `HINDI.md`.

## Capacidades

- Generación de música a partir de una descripción textual (caption) y una letra (lyrics), con salida en WAV estéreo a 48 kHz.
- Control de duración (`--duration`) y de pasos del DiT (`--steps`, por defecto 15).
- Reproducibilidad mediante semilla (`--seed`).
- Romanización de letras en escritura telugu y devanagari a su forma romanizada, con reglas para palabras compuestas y palabras inglesas intercaladas.
- Generación rápida: unos 180 tokens musicales por segundo en una NVIDIA GB10.
- Compatibilidad con backend vLLM 0.34 para el modelo de lenguaje y PyTorch con CUDA para el audio.
- No se documentan capacidades de tool calling, agentes, visión, audio o razonamiento multi-paso.
- El modelo no admite letras ni captions en escrituras distintas del latín, telugu o devanagari (chino, tamil, kannada, etc.).

## Casos de uso

- Generación de canciones folk en telugu para proyectos culturales o editoriales: se prepara la letra con `romanize/telugu.py`, se pasa un caption descriptivo (por ejemplo, "Telugu folk song, warm male vocal, acoustic guitar and tabla, joyful") y se obtiene un WAV de 48 kHz en menos de un minuto en una GB10.
- Producción de maquetas musicales en hindi para compositores: el pipeline permite fijar duración y semilla, y ajustar el número de pasos del DiT para equilibrar calidad y tiempo.
- Prototipado de jingles o sintonías con voz cantada en lenguas indias: el coste del conjunto (unos 4,5 GB) hace viable ejecutarlo en hardware de gama media.
- Experimentación en investigación sobre música cantada multilingüe: el repositorio incluye el parche de loaders y los scripts, lo que permite reproducir cambios y aplicar validaciones por semilla.
- Integración en herramientas de creación musical locales para hablantes de telugu o hindi: el script `sing.py` expone una interfaz de línea de comandos sencilla con caption, letra, duración y semilla.
- Evaluación de técnicas de reducción y cuantización (int8 en LM y DiT, float16 en decodificador): la model card documenta la mejora de velocidad (de ~30 a ~180 tokens/s) frente al BF16 liberado, lo que permite comparar directamente.
- Aplicaciones educativas para enseñar a romanizar letras en telugu y hindi: los documentos `TELUGU.md` y `HINDI.md` explican las reglas aplicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es de velocidad: ~180 tokens musicales por segundo en una NVIDIA GB10, frente a ~30 del modelo BF16 liberado, con una canción de 3 minutos generada en menos de un minuto una vez cargados los modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el conjunto completo pesa unos 4,5 GB, por lo que cabría en GPUs con 8-12 GB si el overhead de vLLM y PyTorch lo permite. No confirmado en la model card.
- GPU recomendadas: la model card menciona una NVIDIA GB10 como entorno de prueba. No se listan otras GPUs (A100, H100, RTX 4090).
- ¿Cabe en GPU de consumo? No confirmado; el tamaño reducido de los modelos (~4,5 GB) sugiere que sí en GPUs con suficiente VRAM, pero no hay validación publicada.
- Opciones de despliegue: vLLM 0.34 como backend del LM, PyTorch con CUDA para el audio, más el parche de loaders para el código fuente de ACE Music V1 Flash (commit `4833e5f49b751386b29c4e0137f0c0e4f1a6bf77`).
- Latencia y throughput: ~180 tokens musicales/s en GB10; una canción de 3 minutos en menos de un minuto tras la carga. La opción `--gpu-memory-utilization 0.3` permite compartir GPU con otros procesos sin afectar la música generada.
- Salida: WAV estéreo a 48 kHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| viswamaicoe/ace-music-telugu-hindi | No disponible (repo 5,4 GB) | No disponible | ~180 tokens/s en GB10 (3 min en <1 min) | ACE Music v1 Flash Community License | Hugging Face (0 descargas, 0 likes) |
| ACE Music v1 Flash BF16 (original, TimeDomain) | No disponible | No disponible | ~30 tokens/s en GB10 | ACE Music v1 Flash Community License | https://acemusic.ai y repo GitHub |
| Otros modelos text-to-music | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparativa directa documentada es frente al ACE Music v1 Flash BF16 original, del que esta versión reduce el tamaño y multiplica por seis la velocidad de generación de tokens musicales. No hay información sobre otros modelos comparables en la documentación disponible.

## Limitaciones y advertencias

- La tabla de tokens solo conserva latín, telugu y devanagari: no funcionará con letras o captions en chino, tamil, kannada ni otras escrituras.
- ACE Music articula mal la escritura telugu y el devanagari; la model card indica que es imprescindible romanizar las letras con los scripts incluidos para obtener buena dicción.
- Las palabras compuestas en telugu necesitan espacios entre sus partes, y las palabras inglesas dentro de letras en telugu deben reescribirse tal como las pronunciaría un cantante.
- Riesgo de alucinación y sesgos: no documentado en la información disponible, pero los modelos generativos de música pueden producir letras inventadas o pronunciaciones erróneas.
- Licencia: el uso comercial está permitido bajo la ACE Music v1 Flash Community License solo hasta 500.000 USD de ingresos anuales; superado ese umbral hay que notificarlo a TimeDomain y, tras 90 días, obtener una licencia separada.
- Ofrecer el modelo como servicio de generación musical (API o sitio web orientado a música) requiere licencia escrita adicional, independientemente de los ingresos.
- Los productos que lo usen deben mostrar "ACE Music" enlazado a https://acemusic.ai (sección 3 de la licencia).
- Prohibido imitar la voz de un cantante real o presentar la salida como interpretación de una persona real (exhibito A).
- El usuario necesita tener los derechos de las letras que utilice.
- Requiere aplicar un parche específico sobre el código fuente de ACE Music V1 Flash en un commit concreto (`4833e5f...`); otras versiones del repositorio pueden no ser compatibles.
- El repositorio lleva 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/viswamaicoe/ace-music-telugu-hindi
- Licencia: https://huggingface.co/viswamaicoe/ace-music-telugu-hindi/blob/main/LICENSE
- ACE Music: https://acemusic.ai
- Código fuente ACE Music V1 Flash: https://github.com/ACE-Music/ACE-Music-V1-Flash (commit usado: 4833e5f49b751386b29c4e0137f0c0e4f1a6bf77)
- Modelo base de la familia: ACE Music v1 Flash de TimeDomain, Inc.
