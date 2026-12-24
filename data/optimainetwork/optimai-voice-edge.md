# optimainetwork/OptimAI-Voice-Edge

## Resumen

OptimAI Voice Edge es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por optimainetwork (OptimAI) como parte de su familia OptimAI Edge de modelos pequeños orientados a creadores. Su propuesta principal es comprimir cuatro voces sintéticas en apenas 43 MB de pesos en formato ONNX, de modo que la generación de audio ocurra íntegramente en el dispositivo: en una página web mediante WebAssembly, en un portátil sin tarjeta gráfica o en cualquier entorno sin servidor.

El modelo se distribuye como tres grafos ONNX encadenados (`text.onnx` de 6,8 MB, `flow.onnx` de 18,3 MB y `sound.onnx` de 18,0 MB) que convierten texto en una representación intermedia, la refinan mediante un flujo de difusión o transporte iterativo y generan finalmente muestras de audio mono a 24 kHz. Las voces disponibles son Ava, Ivy, Leo y Max, todas inventadas a partir de descripciones escritas y no basadas en personas reales.

Es relevante ahora porque demuestra que la síntesis de voz de calidad razonable (UTMOS entre 4,37 y 4,41 sobre 5) cabe en un paquete de decenas de megabytes ejecutable en el navegador sin GPU, lo que habilita aplicaciones offline y con privacidad por diseño para audio generado localmente. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres grafos ONNX (texto -> representación intermedia -> flujo iterativo -> vocoder basado en Vocos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS; la model card recomienda procesar una frase cada vez) |
| Tipos de cuantizacion | no disponible (pesos ya almacenados en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | inglés (en). La model card advierte que existe un segundo idioma en los ficheros pero no está entrenado y no debe usarse |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (tres grafos: text.onnx, flow.onnx, sound.onnx) más voice.json con símbolos, voces y ajustes |
| Tamano del paquete | 43 MB aproximados en total (6,8 MB + 18,3 MB + 18,0 MB) |
| Frecuencia de muestreo de salida | 24 kHz, mono |
| Voces incluidas | Ava, Ivy, Leo, Max (y una quinta, nora, presente pero deshabilitada por menor calidad) |
| Libreria | onnx (ejecutable con onnxruntime y onnxruntime-web) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de síntesis neuronal en tres etapas empaquetadas como grafos ONNX independientes. La primera (`text.onnx`, 6,8 MB) recibe los identificadores de tokens, el idioma, la voz y la velocidad, y produce una guía (`guide`) que describe el contorno del sonido. La segunda (`flow.onnx`, 18,3 MB) parte de ruido `x` y aplica un proceso iterativo (el ejemplo usa 2 pasos; con `--steps 4` la lectura es algo más suave y lenta) guiado por esa guía, el tiempo `t` y la voz, añadiendo `way / steps` a `x`. La tercera (`sound.onnx`, 18,0 MB) convierte la mel final en muestras de audio mono a 24 kHz. Según los créditos de la model card, el vocoder final se basa en Vocos de Charactr (MIT) y el modelo se destiló a partir de VoxCPM2 de OpenBMB (Apache 2.0).

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; esa información figura como no disponible. Sí se indica que la pronunciación se apoya en el CMU Pronouncing Dictionary y que los nombre desconocidos se leen letra a letra salvo que se especifiquen los fonemas entre llaves (por ejemplo, `{K EH1 L AH0 W EY2}`). Las métricas publicadas corresponden a 60 frases por voz nunca vistas en entrenamiento.

## Capacidades

- Generación de voz en inglés para cuatro voces sintéticas (Ava, Ivy, Leo, Max), con control de velocidad (`speed`) y del número de pasos de muestreo.
- Síntesis de texto a audio a 24 kHz, pensada para lectura en voz alta de frases u oraciones individuales; el ejemplo divide el texto automáticamente.
- Ejecución en el dispositivo: los tres grafos se ejecutan de forma secuencial en `onnxruntime-web` sobre WebAssembly dentro del navegador.
- Uso offline y con procesamiento local: no requiere servidor ni tarjeta gráfica.
- Control de pronunciación mediante el CMU Pronouncing Dictionary y notación de fonemas entre llaves para nombres propios.
- Compatibilidad con Python (onnxruntime) y con navegador (onnxruntime-web / WebAssembly).
- No soporta estilos expresivos: la model card aclara que no grita, susurra, ríe ni canta; su punto fuerte es la lectura calmada.
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso: es un modelo de síntesis de voz, no un modelo de lenguaje conversacional.

## Casos de uso

- Locución para vídeos cortos, anuncios y explicativos: se puede generar la voz en local con `example.py` y exportar a WAV a 24 kHz, sin depender de servicios externos ni asumir costes por llamada.
- Lectura en voz alta de artículos, relatos y lecciones: el paquete de 43 MB cabe en cualquier dispositivo y la aplicación puede funcionar de forma offline en un portátil o navegador.
- Aplicaciones que deben mantener las palabras en el dispositivo del usuario: al ejecutar todo el pipeline en WebAssembly, el texto no sale del navegador, lo que encaja en escenarios de privacidad por diseño.
- Borradores rápidos de voz antes de grabar: permite validar guiones y ritmos con las cuatro voces antes de contratar una locución real.
- Prototipos web de accesibilidad: lectura automática de contenido en páginas web mediante un pequeño conjunto de flujos ONNX cargado en el cliente.
- Integración en herramientas de autor para creadores: la familia OptimAI Edge apunta a ser una pieza ligera dentro de flujos creativos locales, y este modelo aporta la parte de voz sin dependencia de servidores.
- Generación de audio en entornos con recursos limitados: no necesita GPU ni una máquina potente, por lo que es adecuado para portátiles, mini-PCs o contenedores de bajo consumo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 60 frases por voz no vistas en entrenamiento:

| Voz | Naturalidad (UTMOS, 1-5) | Palabras mal escuchadas por reconocedor (WER) |
|---|---|---|
| Ava | 4.41 | 1.4% |
| Ivy | 4.38 | 1.1% |
| Leo | 4.40 | 0.6% |
| Max | 4.37 | 0.8% |

Rendimiento en velocidad: aproximadamente 0,2 segundos de cómputo por cada segundo de audio, en un solo hilo dentro de un navegador de escritorio sobre Apple M1 Pro. No se han medido tiempos en teléfono. Las métricas de UTMOS y del reconocedor son automáticas y no sustituyen opiniones humanas.

## Requisitos de hardware

- Paquete de apenas 43 MB en disco, ejecutable tanto en Python con `onnxruntime` como en navegador con `onnxruntime-web` sobre WebAssembly.
- No requiere GPU: la model card indica ejecución en CPU y en el dispositivo, con velocidad medida en un navegador de escritorio sobre Apple M1 Pro.
- Por tamaño, cabe holgadamente en cualquier portátil, mini-PC o dispositivo móvil; la model card indica que no se ha medido todavía en teléfono.
- Opciones de despliegue documentadas: Python (`onnxruntime`, `numpy`, ejemplo `example.py`) y navegador (`onnxruntime-web` sobre WebAssembly); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput estimados: aproximadamente 0,2 segundos de trabajo por segundo de audio generado en un hilo de navegador de escritorio; con `--steps 4` la lectura es más suave pero más lenta que con 2 pasos.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros modelos TTS en la información proporcionada más allá de las referencias de sus componentes (VoxCPM2 como modelo maestro y Vocos como vocoder). A continuación se resume únicamente lo conocido del modelo y se indica qué no está disponible:

| Modelo | Tamaño | Contexto / idioma | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OptimAI Voice Edge | 43 MB (3 grafos ONNX) | inglés | UTMOS 4,37-4,41; WER 0,6-1,4% | Apache 2.0 | Hugging Face (optimainetwork) |
| VoxCPM2 (OpenBMB) | no disponible | no disponible | no disponible | Apache 2.0 | no disponible en los datos |
| Vocos (Charactr) | no disponible | vocoder | no disponible | MIT | no disponible en los datos |

Para el resto de alternativas de la misma categoría, el estado es "no disponible" en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: los ficheros incluyen un segundo idioma pero no está entrenado; la model card pide explícitamente no usarlo.
- Existe una quinta voz (`nora`) en los ficheros, pero es más débil que las demás y el ejemplo la deja fuera por defecto.
- El estilo expresivo es limitado: no grita, susurra, ríe ni canta; solo lectura calmada.
- Expansión de números, precios, fechas y abreviaturas: no la realiza; hay que escribirlos como palabras ("fourteen dollars", "Doctor Lee").
- Pronunciación: depende del CMU Pronouncing Dictionary; los nombres ausentes se leen letra a letra salvo que se indiquen fonemas entre llaves.
- Calidad: las métricas son automáticas (UTMOS y WER de un reconocedor) y no reflejan opiniones humanas; la model card sugiere procesar una frase cada vez para obtener el mejor resultado.
- Licencia: Apache 2.0 permite uso comercial sin restricciones relevantes; los créditos de componentes (Vocos MIT, VoxCPM2 Apache 2.0) y la licencia del CMU Pronouncing Dictionary están recogidos en NOTICE.txt y LICENSE-cmudict.txt.
- Advertencia ética: las voces son sintéticas e inventadas; hay que indicar cuándo una voz es artificial si podría confundirse con una persona real, y no emplearla para engañar, suplantar o poner palabras en boca de alguien.
- Sin datos de rendimiento medidos en teléfono móvil.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/optimainetwork/OptimAI-Voice-Edge
- Sitio del autor: https://optimai.studio
- Paquete `onnxruntime-web`: https://www.npmjs.com/package/onnxruntime-web
- Muestras de audio: https://huggingface.co/optimainetwork/OptimAI-Voice-Edge/resolve/main/samples/ava.mp3, ivy.mp3, leo.mp3 y max.mp3 (en la carpeta `samples/`)
- Ficheros de licencia y créditos incluidos en el repositorio: LICENSE, NOTICE.txt, LICENSE-cmudict.txt
- No se han proporcionado enlaces a paper, blog ni repositorio de código adicionales más allá del ejemplo `example.py` dentro de la ficha de modelo.
