# yelarys/noclip

## Resumen

noclip es un modelo neuronal del mundo ("world model") desarrollado por yelarys que genera, fotograma a fotograma, una partida en primera persona de los Backrooms a partir de las pulsaciones de teclado y el movimiento del ratón. Se trata de un transformer causal de 211 millones de parámetros entrenado desde cero sobre un simulador procedural de 18 niveles de los Backrooms, sin mapa ni motor de juego detrás de la imagen: el modelo inventa cada fotograma en tiempo real a 10 fotogramas por segundo en una sola GPU.

El modelo combina un transformer causal que opera sobre latentes de vídeo de 16x9x32 (obtenidos con un autoencoder DC-AE con factor de compresión 32x) con un decodificador de fotogramas derivado de DC-AE-lite y ajustado fino sobre los fotogramas del simulador. La arquitectura usa atención factorizada (dentro del fotograma y entre fotogramas en la misma posición), condicionamiento por acción y por nivel, y muestreo por flow matching con 12 pasos de un integrador de segundo orden.

Es relevante como demostración práctica de modelos del mundo interactivos y jugables a escala reducida: entrena desde cero sobre datos puramente sintéticos, mantiene coherencia temporal durante decenas de segundos y se ejecuta con unos 3,1 GB de VRAM en una RTX 5000 Ada. Publicado bajo licencia Apache 2.0, incluye código, simulador y servidor de juego en su repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atencion factorizada (intra-fotograma y entre fotogramas en la misma posicion), condicionado por accion y nivel; autoencoder DC-AE (32x) para latentes y decodificador DC-AE-lite ajustado |
| Parametros totales | 210.608.672 (modelo del mundo); el repositorio incluye ademas decodificador grande (~1,07 GB), decodificador pequeno (~80 MB), codificador (~245 MB) y lector de eventos (~0,4 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de los ultimos 24 fotogramas (2,4 s a 10 fps) mas hasta 8 fotogramas de memoria recuperados por pose |
| Tipos de cuantizacion | no disponible; pesos en float32 |
| Idiomas soportados | no disponible (modelo de video, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, decoder.safetensors, decoder_small.safetensors, encoder.safetensors, events.safetensors) |

## Arquitectura y entrenamiento

El nucleo es un transformer causal de anchura 768, 16 capas y 12 cabezas que procesa latentes de 16x9x32 de los ultimos 24 fotogramas de video 512x288 a 10 fps, comprimidos 32x mediante un autoencoder DC-AE. La atencion se factoriza en dos ejes: dentro de cada fotograma y entre fotogramas en la misma posicion espacial. Cada fotograma se condiciona con 11 columnas de accion (movimiento, desplazamiento lateral, giro, inclinacion, sprint, linterna, noclip, uso y tres columnas de estado) y con el nivel. Ademas se incorporan hasta 8 fotogramas de memoria recuperados por pose de momentos anteriores del sueno.

El entrenamiento se realizo desde cero exclusivamente sobre el simulador incluido en el repositorio, con unos 123 millones de fotogramas en tres etapas (53M, 40M y 30M) mientras el simulador crecia de 12 a 18 niveles; la ultima etapa muestreo ventanas de 16 millones de fotogramas (440 horas de juego guionizado). Se uso flow matching con teacher forcing sobre contexto ligeramente ruidoso; en la mitad de los lotes el contexto es la propia estimacion del modelo en una pasada, lo que evita que el sueno derive de inmediato. El muestreo emplea 12 pasos de un integrador de segundo orden (Adams-Bashforth) por fotograma, sin guidance. El entrenamiento se llevo a cabo con 6 a 11 GPU RTX 5000 Ada durante dos dias, y los pesos publicados son una media movil de las rondas de entrenamiento.

## Capacidades

- Generacion de video interactivo en primera persona: dibuja cada fotograma a partir de las acciones del jugador (WASD, raton, Shift, F, N, R) a 10 fps y 512x288.
- Coherencia temporal a corto y medio plazo: mantiene un nivel como un lugar reconocible durante decenas de segundos.
- Memoria de lugares por pose: recuerda hasta 8 fotogramas anteriores del sueno para sostener la escena.
- Condicionamiento por nivel: reproduce 18 niveles distintos de los Backrooms con estilos visuales propios.
- Control de acciones: responde de forma fiable a caminar y mirar; puertas y entidades aparecen pero no de forma fiable bajo peticion.
- Lectura de eventos: un pequeno modulo (events.safetensors) detecta golpes y muertes a partir de los latentes para disparar sonidos.
- No es un modelo de texto ni de lenguaje: no soporta tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Demostracion de modelos del mundo interactivos: sirve como referencia jugable para investigar world models neuronales que sustituyen a un motor de juego, con codigo y simulador abiertos.
- Investigacion en flow matching para video: el pipeline de entrenamiento (teacher forcing con contexto ruidoso y estimacion propia) es un banco de pruebas reproducible para tecnicas de generacion de video autoregresiva.
- Generacion de entornos sinteticos para videojuegos: el simulador procedural de 18 niveles puede usarse para generar datos de entrenamiento o prototipos de escenarios.
- Pruebas de latencia e inferencia en tiempo real: con 47 ms por fotograma en RTX 5000 Ada y 3,1 GB de VRAM, es un caso de estudio de despliegue de transformers en bucle cerrado con requisitos de 100 ms.
- Educacion y divulgacion: el servidor de juego local (http://127.0.0.1:8765/) permite experimentar con un modelo generativo interactivo sin infraestructura compleja.
- Benchmark de decodificadores de video: la comparacion entre decoder.safetensors (1,07 GB) y decoder_small.safetensors (80 MB, unas 15 veces mas barato) permite evaluar el compromiso calidad-coste en decodificacion de fotogramas.
- Prototipado de experiencias tipo "dream" o arte generativo interactivo: la mecanica de "caer en otro nivel" y "nuevo sueno" ofrece una base para instalaciones o demos artisticas.

## Benchmarks y rendimiento

Los datos publicados corresponden a una replique sin control humano: se muestran 8 fotogramas grabados del simulador y solo las teclas registradas, comparando cada fotograma generado con el del simulador (96 episodios, 12 pasos de muestreo).

| Metrica | Resultado |
|---|---|
| Similitud con el simulador en el primer segundo (PSNR) | 26,7 dB (30 dB seria casi identico) |
| Similitud a los doce segundos (PSNR) | 17,3 dB (dibuja salas propias, no las del simulador) |
| Fotogramas en blanco entre 9 y 12 s (pared desnuda, niebla, oscuridad) | 48% (en los fotogramas del simulador: 12%) |
| Tiempo por fotograma en RTX 5000 Ada, 12 pasos | 47 ms (el juego permite 100 ms) |
| Memoria de GPU durante el juego | 3,1 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 3,1 GB durante el juego en RTX 5000 Ada; el autor indica que basta una GPU NVIDIA con unos 4 GB de memoria libre (o un Mac).
- GPU recomendadas: RTX 5000 Ada (medicion oficial); cualquier GPU NVIDIA con al menos 4 GB libres; en Mac se usa el decodificador pequeno.
- Cabe en GPU de consumo: si, con 4 GB o mas de VRAM; en equipos sin GPU NVIDIA se emplea decoder_small.safetensors (unas 15 veces mas barato, algo mas suave).
- Opciones de despliegue: servidor de juego propio del repositorio (`python -m wm.play`) con PyTorch 2.8.0 (CUDA 12.8 en Windows); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 47 ms por fotograma con 12 pasos en RTX 5000 Ada, equivalente a unos 21 fps de capacidad frente a los 10 fps objetivo; el decodificador pequeno reduce el coste de decodificacion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables en la informacion proporcionada. Como referencias conceptuales de la misma categoria (modelos del mundo neuronales jugables) podrian citarse Genie o GameNGen, pero no se han facilitado sus especificaciones ni resultados en esta informacion, por lo que la comparacion cuantitativa figura como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| noclip | 210,6 M | 24 fotogramas + 8 de memoria | Apache 2.0 | Pesos y codigo publicos |
| Alternativas de world models jugables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Coherencia limitada: un nivel se mantiene como lugar durante decenas de segundos; cuando la imagen se disuelve, el servidor de juego reubica al jugador en otro nivel.
- Control parcial: caminar y mirar se obedecen, pero puertas y entidades aparecen sin fiabilidad bajo peticion.
- Memoria espacial corta: los lugares se recuerdan por momentos, no tras recorridos largos.
- Estetica fija del simulador: 512x288, 10 fps y texturas procedurales; no generaliza a otros dominios visuales.
- Evaluacion restringida: no se ha evaluado fuera de su propio simulador.
- Deriva visual: a los 12 segundos la similitud cae a 17,3 dB y aumenta la proporcion de fotogramas en blanco (48% frente al 12% del simulador).
- No es un modelo de lenguaje: no ofrece generacion de texto, codigo, matematicas ni soporte multilingue; no aplican riesgos de alucinacion textual, pero si de contenido visual inventado.
- Licencia Apache 2.0 permite uso comercial, pero el decodificador grande deriva de DC-AE-lite de MIT HAN Lab y NVIDIA, cuyos terminos deben respetarse; el codificador de ese autoencoder se descarga de su repositorio al primer arranque.
- Proyecto no afiliado a ninguna pelicula, juego o wiki de los Backrooms; los nombres de niveles provienen de wikis comunitarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yelarys/noclip
- Codigo, simulador, entrenamiento y servidor de juego: https://github.com/Yelar/noclip
- Actualizaciones del autor en X: https://x.com/yelaryss
- Paper del autoencoder DC-AE (arXiv:2410.10733): https://arxiv.org/abs/2410.10733
- Decodificador base DC-AE-lite (MIT HAN Lab y NVIDIA): https://huggingface.co/mit-han-lab/dc-ae-lite-f32c32-sana-1.1-diffusers
