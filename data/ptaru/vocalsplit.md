# ptaru/VocalSplit

## Resumen
VocalSplit es una red neuronal de separación de fuentes vocales desarrollada por el usuario ptaru, distribuida como paquete Core ML para iOS y macOS y como pesos cuantizados de 3,6 MB para navegador. Estima el tallo vocal de una mezcla musical y obtiene el instrumental como residuo, lo que permite aislar la voz de una canción en dispositivos Apple sin depender de la nube.

Deriva de SC-Former Small, con 13,8 millones de parámetros, y se ha destilado en parte a partir de dos profesores mayores (Mel-Band RoFormer y BS-Roformer-HyperACE v2). Con una entrada de 44,1 kHz en estéreo por bloques de 4 segundos con solapamiento del 18 % y cuantización agresiva (INT8 en Core ML y unos 2 bits de media por peso en la versión web), logra 10,41 dB de SDR en voces y 17,04 dB en instrumental sobre MUSDB18-HQ. Su relevancia actual radica en que demuestra inferencia de separación musical a 61× tiempo real en un iPhone y a 98× en un M2 Max con Neural Engine y GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SC-Former Small (transformer de separación de fuentes) |
| Parametros totales | 13,8 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por bloques de 4 segundos con 18 % de solapamiento) |
| Tipos de cuantizacion | pesos INT8 (Core ML) y ~2 bits de media empaquetados con WeightPack (web); activaciones INT8 en 40 de las 48 capas del transformer y FP16 en el resto (Core ML), FP16/FP32 (web) |
| Idiomas soportados | no disponible (el modelo opera sobre audio, no sobre texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aar` Core ML (3,7 MB, 18,0 MB instalado) y `weightpack` web (3,6 MB) |

## Arquitectura y entrenamiento
VocalSplit es una red de separación de fuentes vocales basada en SC-Former Small. Recibe audio estéreo a 44,1 kHz troceado en fragmentos de 4 segundos con un 18 % de solapamiento, estima una máscara compleja que se multiplica por el espectrograma de la canción y devuelve el tallo vocal; el instrumental se obtiene restando la voz a la mezcla original.

El entrenamiento consta de dos fases. Primero, SC-Former Small se afinó durante seis horas en una GPU A100, destilando parcialmente el conocimiento de dos profesores mayores, Mel-Band RoFormer y BS-Roformer-HyperACE v2. Segundo, para la versión web se cuantizaron los pesos y se volvió a afinar el modelo para que su salida coincidiera con la del modelo sin cuantizar. Tanto la versión Core ML como la web se generan a partir de los pesos resultantes de esta segunda fase.

## Capacidades
- Separación de tallos vocales e instrumentales en audio musical estéreo a 44,1 kHz.
- Inferencia completamente local en dispositivos Apple (iOS 17 o macOS 14 en adelante).
- Ejecución con Core ML usando CPU, GPU, Neural Engine o Neural Engine y GPU combinados.
- Versión web con runtime propio basado en WebGPU que reduce la voz de cualquier canción y sincroniza la letra con WordSync.
- Procesamiento de archivos por bloques de 4 segundos, lo que permite tratar canciones completas pese al tamaño reducido del modelo.
- Sin capacidades de texto, tool calling, agentes ni procesamiento multilingüe: la ficha no declara ninguna de ellas y el pipeline es exclusivamente `audio-to-audio`.

## Casos de uso
- Eliminación de voz en reproductores para iOS y macOS: integrar el paquete Core ML en una app y proceso las canciones en el dispositivo a velocidades entre 21× y 98× respecto a tiempo real según la unidad de cómputo.
- Karaoke en el navegador: la versión WebGPU puede poner el instrumental como pista principal mientras muestra la letra sincronizada mediante WordSync.
- Producción musical y karaoke de bajo coste: aislar la voz para remezclas o crear pistas de acompañamiento sin subir el audio a un servidor.
- Investigación en procesamiento de audio: el modelo cuantizado a ~2 bits por peso sirve como referencia rápida para estudiar el impacto de la cuantización agresiva en SDR de separación.
- Sincronización de letras y visualización: al obtener un tallo vocal limpio, se simplifica la alineación automática de letras y la detección de actividad vocal.
- Pruebas de despliegue de modelos en el Neural Engine: el modelo permite medir el rendimiento de Core ML con 40 de 48 capas en INT8 y el resto en FP16 sin depender de servicios externos.

## Benchmarks y rendimiento

| Modelo/version | Median vocals (SDR) | Median instrumental (SDR) | Median vocals 25 canciones retenidas |
|---|---:|---:|---:|
| Core ML | 10,41 dB | 17,04 dB | 10,58 dB |
| Web | 10,46 dB | 17,09 dB | 10,63 dB |

Mediciones sobre las 50 canciones de prueba de MUSDB18-HQ con bloques de 4 segundos y 18 % de solapamiento. La mediana en voces es 10,75 dB (Core ML) y 10,81 dB (web). Las 25 canciones retenidas son la métrica más fiable porque las otras 25 se usaron para elegir la variante a conservar durante el entrenamiento. Core ML se ejecutó en el Neural Engine de un M2 Max; el dato web corresponde a los pesos cuantizados ejecutados en PyTorch sobre GPU, no en navegador.

| Unidades de cómputo | iPhone 17 Pro Max, iOS 27.4 | M2 Max, macOS 27.4 |
|---|---:|---:|
| CPU | 21× | 17× |
| GPU | 40× | 54× |
| Neural Engine (por defecto) | 61× | 46× |
| Neural Engine y GPU | 84× | 98× |

Velocidades expresadas como múltiplos de tiempo real. En un iPhone 17 Pro Max, una canción de 210 segundos tarda 3,4 segundos a 61×.

## Requisitos de hardware
- Modelo compacto: 13,8 millones de parámetros, paquete Core ML de 3,7 MB que se expande a 18,0 MB una vez instalado y pesos web de 3,6 MB. Cabe sin problema en cualquier dispositivo Apple reciente.
- Requiere iOS 17 o macOS 14 como mínimo; el runtime web requiere WebGPU.
- En iPhone 17 Pro Max, la carga inicial tarda unos 8 segundos (0,06 segundos las siguientes) mientras Core ML especializa el modelo para el Neural Engine; el uso máximo de memoria durante la reconstrucción del paquete fue de 179 MB.
- Reconstrucción del paquete Core ML en dispositivo en unos 0,5 segundos en un iPhone 17 Pro Max.
- No se especifican requisitos de VRAM para GPU de escritorio ni soporte directo en entornos Linux con vLLM, Ollama o TGI: las opciones de despliegue documentadas son Core ML en Apple (con CLI `vocalsplit-cli` y la bandera `--gpu`) y el runtime WebGPU de VocalSplit-web.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VocalSplit | 13,8 M | bloques de 4 s a 44,1 kHz | 10,41 dB voces / 17,04 dB instrumental (Core ML, MUSDB18-HQ) | Apache 2.0 | Core ML y web |
| Mel-Band RoFormer | no disponible | no disponible | no disponible | no disponible | utilizado como profesor en la destilación |
| BS-Roformer-HyperACE v2 | no disponible | no disponible | no disponible | no disponible | utilizado como profesor en la destilación |

Los dos profesores citados se usan en la destilación, pero no hay datos comparativos publicados en la información disponible sobre parámetros, contexto ni SDR propio; no se dispone de alternativas adicionales documentadas en esta ficha.

## Limitaciones y advertencias
- No distingue voz principal de coros: estima toda la voz cantada junta.
- La calidad varía mucho entre canciones: el SDR vocal oscila entre 0,9 y 16,5 dB con la versión Core ML, por lo que puede haber voz tenue en instrumentales y instrumentos tenues en vocales.
- Las canciones de prueba son mayoritariamente pop y rock occidentales, así que el rendimiento puede empeorar en otros géneros.
- No apto para audio en directo: necesita bloques de 4 segundos.
- Licencia Apache 2.0 en código y modelo, pero basado en SC-Former Small (el detalle de la licencia del modelo origen queda truncado en la model card).
- El repositorio declara 0 descargas y 0 likes y un tamaño de 0,0 GB, lo que sugiere que puede tratarse de una versión recién publicada o sin pesos cargados en la ficha; conviene verificar el contenido real antes de integrarlo.
- En macOS, la GPU puede resultar más lenta que el Neural Engine si otros procesos la están utilizando.

## Enlaces
- Hugging Face: https://huggingface.co/ptaru/VocalSplit
- Runtime web y reproductor: https://github.com/ptaru/vocalsplit-web
- WordSync: https://huggingface.co/ptaru/WordSync
- WeightPack: https://github.com/ptaru/weightpack
