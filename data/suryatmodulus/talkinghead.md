# suryatmodulus/talkinghead

## Resumen

ampixa-talkinghead es un modelo de generación de vídeo de cabezas parlantes (talking-head) a partir de una única fotografía y una pista de audio de voz. Lo desarrolla Ampixa (publicado en Hugging Face bajo el identificador `suryatmodulus/talkinghead`) y resuelve el problema de producir vídeo con sincronización labial (lip-sync) en tiempo real sobre hardware de consumo, sin necesidad de un estudio de captura ni de un actor real. El modelo está empaquetado con la librería `ampixa-talkinghead` y se distribuye como un conjunto de redes neuronales optimizadas para Core ML (Apple silicon), ONNX/TensorRT (NVIDIA) y ONNX Runtime Web (navegador con WebGPU).

La relevancia actual del modelo radica en su rendimiento medido: 36,5 ms por fotograma en un Apple M4 Pro (≈27 fps) y 40,0-40,5 ms por fotograma en una RTX 3050 Ti de portátil con TensorRT (25 fps), con un pico de memoria de aproximadamente 1,7 GB durante la llamada `speak()`. Cada plataforma descarga entre 168 y 169 MB de pesos. Está construido y evaluado específicamente para nepalí e inglés, y se distribuye bajo licencia Apache-2.0.

El modelo deriva de Ditto (antgroup/ditto-talkinghead, Apache-2.0) y de LivePortrait / S2G-MDDiffusion (MIT), e incorpora MediaPipe (Apache-2.0) para el recorte del rostro. No es un modelo de lenguaje ni un transformer de texto: es un pipeline de visión por computador y generación de vídeo condicionado por audio, por lo que sus especificaciones y casos de uso difieren de los de un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de redes neuronales para talking-head audio-driven (derivado de Ditto y LivePortrait / S2G-MDDiffusion); renderizador en tiempo real y renderizador de calidad completa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; procesa audio por clip, no texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos Core ML, ONNX, TensorRT y PyTorch; no se documentan niveles de cuantización) |
| Idiomas soportados | nepalí (ne) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (Apple silicon), ONNX y motores TensorRT (NVIDIA), PyTorch (fallback y modo calidad completa), ONNX para onnxruntime-web (WebGPU) |
| Tamano del repo | 0,6 GB |
| Descarga por plataforma | 169 MB (Apple silicon), 168 MB (NVIDIA) |
| Memoria pico | ~1,7 GB durante `speak()` |
| Pipeline | image-to-video |

## Arquitectura y entrenamiento

El modelo es un pipeline modular de generación de vídeo condicionado por audio, no un transformer monolítico. La carpeta `common/` contiene los modelos de configuración del rostro, audio y movimiento, compartidos por todas las plataformas. Sobre esa base se ofrecen varios renderizadores: `coreml/` para Apple silicon, `onnx/` para NVIDIA (los motores TensorRT se construyen en el primer uso), `realtime/` en PyTorch como fallback, `full/` en PyTorch para modo offline/CPU de calidad completa, y `web/` con todas las redes en ONNX para onnxruntime-web con WebGPU. El archivo `MANIFEST.json` lista cada fichero con su sha256.

La arquitectura deriva de Ditto (antgroup/ditto-talkinghead, Apache-2.0) y de LivePortrait / S2G-MDDiffusion (MIT), con MediaPipe (Apache-2.0) para el recorte del rostro. No se han publicado en la información disponible datos sobre el número de tokens, la composición del dataset de entrenamiento, ni si se aplicó RLHF o DPO. La innovación técnica destacable es la optimización por plataforma: el renderizador Core ML aprovecha el Neural Engine en macOS 14 o posterior (en macOS 14 el decodificador omite el Neural Engine tras una comprobación de precisión integrada y usa la GPU, porque la salida del Neural Engine es incorrecta en esa versión del sistema), mientras que la ruta NVIDIA construye motores TensorRT en el primer uso para alcanzar 25 fps en una GPU de portátil.

## Capacidades

- Generación de vídeo de cabeza parlante a partir de una sola fotografía y un clip de voz, con sincronización labial.
- Inferencia en tiempo real en Apple silicon (macOS 14 o posterior; M4 Pro y M3 Pro medidos) y en NVIDIA con TensorRT (RTX 3050 Ti de portátil medida).
- Ejecución en navegador mediante WebGPU (Chrome o Edge recientes con WebGPU, WebCodecs y JSPI), con todo el pipeline en la GPU del visitante y sin subida de datos.
- Soporte de dos idiomas: nepalí e inglés, con evaluación explícita en ambos.
- API de alto nivel: `Avatar("photo.jpg").speak("speech.wav", "out.mp4")`.
- Instalación vía pip desde el repositorio Git, con extra `[tensorrt]` para NVIDIA.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso, al no ser un modelo de lenguaje.

## Casos de uso

- Doblaje y localización de vídeo: dado un clip de voz en nepalí o inglés y una foto del hablante, el modelo genera un vídeo sincronizado, lo que permite producir versiones localizadas sin regrabar al actor.
- Avatares para atención al cliente: integrado en un backend con la ruta TensorRT o Core ML, un avatar puede responder con voz sintetizada (por ejemplo, sanoTTS del mismo autor) manteniendo una latencia de 25-27 fps, adecuada para vídeo conversacional pregrabado o semien vivo.
- Creación de contenido para redes sociales: un creador puede convertir una foto y una locución en un vídeo de presentación sin equipo de grabación, con el renderizador de calidad completa (`full/`) para resultados offline.
- Demostraciones educativas y museísticas: la model card muestra pinturas de dominio público animadas con voces de sanoTTS, un caso realista para señalización interactiva o audioguías.
- Prototipado en navegador: la demo en ampixa.com/talkinghead permite probar el pipeline en WebGPU sin instalar nada, útil para validar la calidad del lip-sync antes de integrar la librería (aunque a ~245 ms por fotograma en un M4 Pro, no es tiempo real).
- Generación de vídeo para formación corporativa: a partir de fotos de presentadores y guiones de voz, se producen vídeos de e-learning en inglés o nepalí con coste de hardware de consumo.
- Pruebas de accesibilidad: convertir texto a voz y esta a vídeo con un avatar puede servir para contenidos con intérprete sintético en inglés.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Bucle de render, Apple M4 Pro (Core ML) | 36,5 ms/fotograma (≈27 fps) |
| Bucle de render, Apple M3 Pro (Core ML) | 39,9 ms/fotograma (25 fps) |
| Bucle de render, RTX 3050 Ti portátil (TensorRT) | 40,0-40,5 ms/fotograma (25 fps; solo las redes 25,7 ms) |
| Descarga por máquina | 169 MB (Apple silicon), 168 MB (NVIDIA) |
| Memoria pico | ~1,7 GB durante `speak()` |
| Lip-sync (SyncNet LSE-C) | Una build anterior de calidad completa obtuvo 5,23 frente a 5,31 de Ditto (15 casos nepalí + inglés); el renderizador en tiempo real aquí distribuido quedó 0,51 por debajo de Ditto en una prueba de 7 casos |
| Navegador (WebGPU, M4 Pro) | ~245 ms/fotograma (un clip de 10 s tarda ~1 minuto); LSE-C 5,66 frente a 5,44 y 4,54 frente a 4,63 en las mismas entradas |

No se han publicado resultados de benchmarks estándar de LLM (MMLU, HumanEval, GSM8K) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no se especifica VRAM; la memoria pico medida es de ~1,7 GB durante `speak()`.
- GPU recomendadas medidas: Apple M4 Pro y M3 Pro (Core ML, macOS 14 o posterior); NVIDIA RTX 3050 Ti de portátil con TensorRT.
- Cabe en GPU de consumo: sí, según las mediciones en una RTX 3050 Ti de portátil y en Apple silicon de gama M3/M4 Pro.
- Opciones de despliegue: Core ML (Apple silicon), ONNX + TensorRT (NVIDIA), PyTorch como fallback (`realtime/`) y calidad completa offline/CPU (`full/`), y onnxruntime-web con WebGPU en navegador.
- Latencia y throughput: 25-27 fps en las plataformas nativas medidas; ~245 ms/fotograma en navegador con WebGPU en un M4 Pro.
- Requisito de sistema: los paquetes Core ML exigen macOS 14 o posterior; el navegador requiere Chrome o Edge recientes con WebGPU, WebCodecs y JSPI.

## Comparativa con modelos similares

| Modelo | Relación | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| Ditto (antgroup/ditto-talkinghead) | Modelo base del que deriva | Apache-2.0 | GitHub | Referencia de calidad de lip-sync (LSE-C 5,31 frente a 5,23 de la build anterior de ampixa-talkinghead) |
| LivePortrait / S2G-MDDiffusion | Componente del que deriva | MIT | Repositorios públicos | Aporta parte de la arquitectura de animación facial |
| ampixa-talkinghead | Este modelo | Apache-2.0 | Hugging Face, GitHub, demo web | Optimizado para tiempo real en hardware de consumo y para nepalí e inglés |

No se dispone en la información proporcionada de datos de parámetros, contexto ni benchmarks de otras alternativas de talking-head para una comparación cuantitativa más amplia; esos campos figuran como no disponibles.

## Limitaciones y advertencias

- Funciona mejor con una foto frontal y la boca cerrada; los dientes visibles impiden que la boca se cierre correctamente al hablar.
- Rendimiento débil en pinturas estilizadas con barbas densas o pinceladas marcadas, en caras muy pequeñas dentro de planos de cuerpo entero y en perfiles.
- El lip-sync es cercano a Ditto pero no igual: la build de calidad completa quedó ligeramente por debajo (5,23 frente a 5,31) y el renderizador en tiempo real distribuido quedó 0,51 por debajo de Ditto en una prueba de 7 casos.
- En navegador no es tiempo real (~245 ms/fotograma en un M4 Pro), porque el navegador no puede usar el Neural Engine de la ruta nativa Core ML.
- En macOS 14 el decodificador omite el Neural Engine y usa la GPU por un problema de precisión de la salida del Neural Engine en esa versión.
- Solo se ha evaluado en nepalí e inglés; no hay datos sobre otros idiomas.
- Advertencia explícita del autor: no usarlo para suplantar a personas reales ni para hacer que alguien parezca decir cosas que no dijo.
- Riesgo de alucinación visual: no se documenta, pero al ser un modelo generativo de vídeo puede producir artefactos faciales; no hay métricas publicadas de fidelidad fuera de SyncNet.
- Licencia Apache-2.0 permite uso comercial, pero los vídeos derivados de fotos con licencias CC BY-SA deben compartirse bajo CC BY-SA según los créditos de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/suryatmodulus/talkinghead
- Repositorio de código: https://github.com/Ampixa/talkinghead
- Demo en navegador: https://ampixa.com/talkinghead
- Modelo base Ditto: https://github.com/antgroup/ditto-talkinghead
- sanoTTS (voces de las demos): https://huggingface.co/ampixa/sanoTTS
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Vídeo de demostración: https://huggingface.co/ampixa/talkinghead/resolve/main/demo/hero.mp4
