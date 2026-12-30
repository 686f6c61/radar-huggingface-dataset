# yossy79/Koyori-TTS-Large

## Resumen

Koyori-TTS Large v2.1 es un modelo de síntesis de voz (text-to-speech) en japones desarrollado por el autor yossy79, disponible en Hugging Face como paquete ONNX de aproximadamente 0,1 GB. El modelo convierte texto japones en audio WAV mono de 24 kHz y 16 bits con una unica voz sintetica denominada Koyori (semilla de diseno de voz 2081).

La arquitectura combina un analizador linguistico japones (Mecari) que genera 18 caracteristicas por fonema, un modelo acustico MR-Pulse (aproximadamente 7,1 millones de parametros) que predice duracion de fonemas, tono y timbre a intervalos de unos 5,33 ms, y un vocoder Pulse-DDSP que sintetiza la forma de onda. La version 2.1 se entreno durante 32.000 pasos sobre 3.824 frases y elimina el suavizado gaussiano del F0 logaritmico usado en Large v2.0.

Su relevancia reside en que ofrece TTS japones offline con un consumo minimo de recursos: segun mediciones del autor en un Ryzen 7 8840U, el modelo genera audio a 129,2 veces el tiempo real (mediana de 22,84 ms por frase sobre 16 frases de prueba), sin necesidad de GPU ni Node.js. Parte del modelo esta cuantizado a INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acustico MR-Pulse (codificador y decodificador ONNX) + analizador linguistico Mecari + vocoder Pulse-DDSP |
| Parametros totales | Aproximadamente 7,1 millones (modelo acustico); el resto de componentes no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; limite de entrada de 80 caracteres en la demo web |
| Tipos de cuantizacion | Cuantizacion parcial a INT8 de los pesos ONNX; no se documentan otras variantes |
| Idiomas soportados | Japones (ja) |
| Licencia | Koyori Model License 2.0 (etiqueta "other", licencia personalizada) |
| Formato de pesos | ONNX (dos archivos: Large-enc.onnx y Large-dec.onnx, unos 7,80 MB en total) |

## Arquitectura y entrenamiento

El pipeline de sintesis tiene tres etapas. Primero, Mecari analiza la lectura y el acento del texto japones y produce 18 caracteristicas por fonema. Despues, el modelo acustico MR-Pulse, formado por un codificador y un decodificador ONNX con unos 7,1 millones de parametros, predice la duracion de los fonemas, la altura tonal (F0) y los parametros de timbre; predice el tono aproximadamente cada 21,33 ms y alinea la salida con el control acustico a intervalos de unos 5,33 ms. Finalmente, el vocoder Pulse-DDSP genera la forma de onda combinando componentes periodicos y ruido.

La version 2.1 se entreno durante 32.000 pasos completos sobre 3.824 frases, con una revision de los datos de supervision de la duracion fonemica. Respecto a Large v2.0, se elimino el suavizado gaussiano del F0 logaritmico aplicado en inferencia. El audio de entrenamiento se genero a partir de las frases de ROHAN4600 sintetizadas con Irodori-TTS v5 Small. No se documenta el uso de RLHF ni DPO, y el modelo esta parcialmente cuantizado a INT8.

## Capacidades

- Sintesis de voz en japones a partir de texto plano, con salida en WAV mono de 24 kHz y 16 bits.
- Voz unica predefinida (Koyori); no se documentan controles de cambio de hablante ni de clonacion de voz.
- Ejecucion offline en CPU mediante ONNX Runtime y Pulse-DDSP en C++ (build para Windows x64) o WebAssembly (build generica).
- Ejecucion en navegador local con ONNX Runtime Web mediante un servidor HTTP estatico.
- Generacion rapida: el autor reporta una mediana de 22,84 ms y un P95 de 31,64 ms por frase en las 16 frases de referencia, con un factor de tiempo real de 129,2x.
- API de Python (`koyori_tts`) con metodos `synthesize` (devuelve un array float32 de 24 kHz) y `save` (escribe un WAV).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Narracion de videos: el modelo permite generar locuciones en japones para videos de YouTube o material educativo directamente en local con CPU, a partir del texto del guion, con una calidad medida en tiempo real de 129,2x.
- Audios de interfaz de aplicacion: avisos y guias de voz para apps moviles o escritorio en japones, generados previamente como archivos WAV y embebidos en la aplicacion, sin dependencia de servicios en la nube.
- Lectura de articulos y libros: integracion en lectores que convierten texto japones en audio bajo demanda, aprovechando la ejecucion offline y la ausencia de envio de texto a servidores en la version de navegador.
- Prototipado de personajes y juegos: generacion de lineas de dialogo para un personaje con voz concreta (Koyori) en proyectos que requieran produccion comercial de material final, dado que la licencia permite usar las piezas terminadas.
- Accesibilidad y refuerzo educativo: produccion de material de lectura en voz alta para estudiantes de japones o personas con dificultades visuales, con procesado local en equipos modestos.
- Pruebas de concepto de TTS en navegador: demostraciones interactivas desplegables como Hugging Face Spaces o paginas locales, con comparacion entre las variantes Large y Lite del mismo autor.
- Procesado por lotes de guiones: generacion masiva de WAV a partir de listas de frases reutilizando una misma instancia de `Koyori` para evitar reamiento de inicializacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible referidos a metricas de calidad (MOS, WER, MCD). El autor si publica metricas de velocidad medidas en Windows x64 (Ryzen 7 8840U, CPU, Python 3.12, ONNX Runtime 1.32.0 con un hilo de computo, C++ Pulse-DDSP) sobre 16 frases de referencia tras una vuelta de calentamiento y 6 mediciones:

| Metrica | Large (v2.0, Python 2.0.0) | Lite (v2.0) |
|---|---|---|
| Parametros del modelo acustico | ~6,78 M | ~2,09 M |
| Tamano ONNX (2 archivos) | 7,79 MB | 3,04 MB |
| Tiempo de generacion (mediana) | 22,84 ms | 20,29 ms |
| Tiempo de generacion (P95) | 31,64 ms | 26,36 ms |
| Factor de tiempo real | 129,2x | 147,4x |
| Carga inicial de la demo web | ~36,7 MB | ~32,0 MB |

Los valores corresponden a Large v2.0 sin suavizado; para v2.1 el autor indica que los dos archivos ONNX suman unos 7,80 MB. No hay datos de comparacion con otros modelos TTS.

## Requisitos de hardware

- Inferencia en CPU: el autor midio el rendimiento en un Ryzen 7 8840U sin GPU ni Node.js; el modelo esta disenado para CPU.
- VRAM: no aplica en el flujo documentado, que usa ONNX Runtime en CPU; no se publica consumo de memoria.
- GPU recomendadas: no se documentan; el modelo funciona sin GPU.
- Ejecucion en GPU de consumo: posible en teoria usando ONNX Runtime con proveedor CUDA, pero el autor no lo ha verificado ni documentado.
- Despliegue: paquete Python `koyori_tts` 2.1.0 (rueda especifica para Windows x64 con C++ y rueda generica con WebAssembly), ONNX Runtime Web en navegador con servidor HTTP local, y ONNX Runtime convencional en otros entornos.
- Sistemas operativos: Windows x64 documentado; Linux y macOS se indican como no verificados.
- Latencia: mediana de 22,84 ms y P95 de 31,64 ms por frase en el entorno de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Koyori-TTS Large v2.1 | ~7,1 M (modelo acustico) | Texto japones, 80 caracteres en demo web | 22,84 ms mediana, 129,2x tiempo real (CPU, Ryzen 7 8840U) | Koyori Model License 2.0 + Koyori Voice Terms 1.0 | Hugging Face (ONNX, paquete Python, demo web) |
| Koyori-TTS Lite | ~2,09 M (v2.0) | Igual que Large | 20,29 ms mediana, 147,4x tiempo real (v2.0) | Igual que Large | Hugging Face |
| Irodori-TTS v5 Small | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Hugging Face (usado para generar datos de entrenamiento) |

La unica comparacion cuantitativa disponible es entre las variantes Large y Lite del propio autor.

## Limitaciones y advertencias

- Solo soporta japones; no hay evidencia de calidad en otros idiomas.
- Voz unica: no permite elegir hablante ni clonar voces; el locutor es una voz sintetica (semilla 2081).
- Errores de lectura: el autor advierte que nombres propios y cifras pueden leerse mal; recomienda escribir en hiragana las partes problematicas. El acento y las pausas pueden diferir de lo deseado.
- Limite de longitud: la demo web admite hasta 80 caracteres; frases largas pueden detener la sintesis aunque esten dentro del limite, por lo que conviene dividir por puntos.
- Riesgo de uso indebido: la licencia prohibe explicitamente suplantacion de identidad y fines de fraude.
- Restricciones de licencia: la reproduccion de voces para terceros que permita reutilizar la voz de Koyori esta prohibida, igual que la distribucion o venta del audio como material suelto; las obras finales (videos, juegos, lecturas) si pueden usarse comercialmente y venderse. Los creditos son recomendados pero opcionales. La redistribucion del modelo exige incluir las licencias y avisos de terceros y declarar las modificaciones.
- Portabilidad: el build nativo C++ solo esta verificado en Windows x64; Linux y macOS no se han probado. El build generico depende de WebAssembly y de las librerias del entorno.
- Diferencias de audio: la demo web y la version local con ONNX Runtime Web pueden generar ligeras diferencias en la forma de onda.
- No se han publicado metricas objetivas de calidad subjetiva (MOS) ni comparaciones con modelos de terceros.

## Enlaces

- [Hugging Face: yossy79/Koyori-TTS-Large](https://huggingface.co/yossy79/Koyori-TTS-Large)
- [Demo web en Hugging Face Spaces](https://huggingface.co/spaces/yossy79/Koyori-TTS)
- [Model card de Koyori-TTS-Lite](https://huggingface.co/yossy79/Koyori-TTS-Lite)
- [Licencia del modelo (LICENSE-model.md)](https://huggingface.co/yossy79/Koyori-TTS-Large/blob/main/LICENSE-model.md)
- [Condiciones de uso de la voz (speakers/koyori/NOTICE.md)](https://huggingface.co/yossy79/Koyori-TTS-Large/blob/main/speakers/koyori/NOTICE.md)
- [Pesos de la version anterior Large v1.0](https://huggingface.co/yossy79/Koyori-TTS-Large-v1/tree/c3d3ce2c7d9e93eb644e5c6e144152b5de004a6a)
- [Pesos de la version v2.0.1](https://huggingface.co/yossy79/Koyori-TTS-Large/tree/v2.0.1)
- [Muestra de audio WAV](https://huggingface.co/yossy79/Koyori-TTS-Large/resolve/main/samples/koyori.wav)
- [Codigo fuente de Python y C++ (2.1.0)](https://huggingface.co/yossy79/Koyori-TTS-Large/resolve/main/python/koyori_tts-2.1.0-source.zip)
- [Repositorio ROHAN4600 (corpus de textos)](https://github.com/mmorise/rohan4600)
- [Irodori-TTS v5 Small](https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [Fichero SHA256SUMS para verificacion](https://huggingface.co/yossy79/Koyori-TTS-Large/blob/main/SHA256SUMS)
- [Notas de terceros (THIRD_PARTY_NOTICES.md)](https://huggingface.co/yossy79/Koyori-TTS-Large/blob/main/THIRD_PARTY_NOTICES.md)
- [Condiciones de licencia de codigo y librerias (LICENSING.md)](https://huggingface.co/yossy79/Koyori-TTS-Large/blob/main/LICENSING.md)
- [Frases de referencia para benchmark (texts.txt)](https://huggingface.co/yossy79/Koyori-TTS-Large/blob/main/benchmarks/texts.txt)
- [Tiempos medidos (times.csv)](https://huggingface.co/yossy79/Koyori-TTS-Large/blob/main/benchmarks/times.csv)
