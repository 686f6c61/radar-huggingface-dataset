# XformAI-india/gpt_bigcode-santacoder-xrt

## Resumen

`XformAI-india/gpt_bigcode-santacoder-xrt` es una conversion del modelo de completado de codigo SantaCoder 1.1B (bigcode/gpt_bigcode-santacoder) al formato `.xrt`, el runtime de inferencia en dispositivo de XformAI. Cada fichero empaqueta el modelo completo junto con su tokenizador y plantilla de chat, y los pesos son los publicados originalmente: no se ha reentrenado nada, solo cambia el numero de bits por peso entre las distintas variantes.

El modelo base es un transformer decoder-only de 1.1B parametros entrenado por BigCode para completar codigo en Python, Java y JavaScript. Su interes practico aqui es que las variantes cuantizadas (de 16 a 3 bits por peso) permiten ejecutar el modelo en un telefono movil, con entre 592 MB y 2260 MB de huella en disco y velocidades de 8,5 a 32,3 tokens/s sobre un MediaTek Dimensity 1200 a cuatro hilos en CPU.

Es relevante como ejemplo de empaquetado single-file para despliegue on-device, aunque el repositorio es privado, no tiene descargas ni likes registrados y no publica benchmarks propios mas alla de la verificacion de fidelidad del tokenizador y de la eleccion de token frente a la libreria de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPTBigCode, atencion multi-query) |
| Parametros totales | 1.1B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 16, 8, 6, 5, 4 y 3 bits por peso (3 bits con calibracion) |
| Idiomas soportados | no disponible (modelo orientado a lenguajes de programacion) |
| Licencia | bigcode-openrail-m |
| Formato de pesos | `.xrt` (single-file pack con tokenizador y plantilla de chat) |

Variantes publicadas en el repositorio:

| Fichero | Bits por peso | Tamano | Velocidad en telefono |
|---|---|---|---|
| `santacoder-q16.xrt` | 16 | 2260 MB | 8,5 tokens/s |
| `santacoder-q8.xrt` | 8 | 1141 MB | 24,1 tokens/s |
| `santacoder-q6.xrt` | 6 | 1000 MB | 23,4 tokens/s |
| `santacoder-q5.xrt` | 5 | 860 MB | 24,3 tokens/s |
| `santacoder-q4.xrt` | 4 | 720 MB | 31,9 tokens/s |
| `santacoder-q3.xrt` | 3 | 592 MB | 32,3 tokens/s |

Las velocidades se midieron desde la linea de comandos en un MediaTek Dimensity 1200, cuatro hilos, en el procesador. El repositorio ocupa 6,6 GB en total.

## Arquitectura y entrenamiento

La arquitectura subyacente es GPTBigCode, un transformer decoder-only de 1.1B parametros con atencion multi-query, la misma que usa el checkpoint original de BigCode. Esta conversion no modifica la arquitectura ni reentrena pesos: toma el checkpoint publicado y lo reempaqueta en ficheros `.xrt` para el runtime XRT de XformAI, variando unicamente el numero de bits retenidos por peso.

No se proporcionan datos sobre el dataset de entrenamiento original (numero de tokens, composicion, uso de RLHF o DPO) en la informacion disponible; corresponden al modelo base `bigcode/gpt_bigcode-santacoder`. La unica innovacion tecnica documentada es el propio proceso de conversion y empaquetado: la variante de 16 bits elige el mismo token que la libreria de referencia en 96 de 96 posiciones (diferencia maxima en la primera puntuacion de 0,0001) y el tokenizador produce los mismos tokens en 40 de 40 textos de prueba. La variante de 3 bits se redondea con calibracion.

## Capacidades

- Completado de codigo en Python, Java y JavaScript: el modelo continua codigo a partir de un prefijo.
- Generacion de texto condicionada por contexto de codigo, sin modo conversacional.
- Tokenizador y plantilla de chat incluidos en el mismo fichero `.xrt`.
- Ejecucion on-device en CPU de telefono mediante el runtime XRT.
- No dispone de entrenamiento de chat: las preguntas en lenguaje natural devuelven codigo o texto repetido en todas las variantes.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues en lenguaje natural: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado de codigo en editores moviles: el modelo continua lineas y bloques en Python, Java y JavaScript; la variante q4 (720 MB, 31,9 tokens/s) es la mas equilibrada para un telefono de gama media.
- Asistentes de codigo sin conexion: al ejecutarse en CPU con el runtime XRT, permite sugerencias de codigo en entornos sin red ni acceso a la nube.
- Prototipado de despliegue on-device: sirve como caso de prueba para medir latencia y consumo de memoria de XRT en dispositivos Android con SoC Dimensity 1200 o similar.
- Relleno de plantillas de codigo repetitivo: generacion de fragmentos boilerplate en Java o JavaScript a partir de un prefijo bien definido.
- Evaluacion de cuantizacion: comparar las variantes q16 a q3 en calidad de completado y velocidad para elegir el punto de equilibrio en un producto.
- Educacion y demos de inferencia local: ejecutar un modelo de 1.1B en un telefono para ilustrar tecnicas de cuantizacion y empaquetado single-file.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son las velocidades de generacion por variante en el MediaTek Dimensity 1200 (cuatro hilos, CPU), recogidas en la tabla de especificaciones, y la verificacion de fidelidad del empaquetado: 96 de 96 tokens identicos y 0,0001 de diferencia maxima en la primera puntuacion para q16, y 40 de 40 textos con tokenizacion identica.

## Requisitos de hardware

- VRAM o memoria necesaria: entre 592 MB (q3) y 2260 MB (q16) de huella en disco; el modelo se ejecuta en el procesador del dispositivo, no en GPU.
- GPU recomendadas: no disponible; las capas se ejecutan en CPU porque no existen kernels de dispositivo para este tipo de modelo en XRT.
- Cabe en telefono movil: si, medido en un MediaTek Dimensity 1200 con cuatro hilos.
- Cabe en GPU consumer: no disponible (no hay soporte de kernels GPU documentado).
- Opciones de despliegue: runtime XRT de XformAI con ficheros `.xrt`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: de 8,5 tokens/s (q16) a 32,3 tokens/s (q3) en el Dimensity 1200; no se publican latencias por token ni datos de otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt_bigcode-santacoder-xrt | 1.1B | no disponible | `.xrt` cuantizado (3-16 bits) | bigcode-openrail-m | repositorio privado, 0 descargas |
| bigcode/gpt_bigcode-santacoder | 1.1B | no disponible en la informacion | safetensors/PyTorch | bigcode-openrail-m | publico en Hugging Face |
| Alternativas de completado de codigo de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, del que esta ficha es una conversion de formato y cuantizacion; no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No tiene entrenamiento de chat: las preguntas en lenguaje natural producen codigo o texto repetido en todas las variantes.
- Solo cubre Python, Java y JavaScript como lenguajes de programacion.
- Riesgo de alucinacion en codigo: al ser un modelo de completado, puede generar APIs o fragmentos inexistentes; no hay datos de evaluacion de calidad en la informacion disponible.
- La licencia BigCode OpenRAIL-M impone restricciones de uso; deben revisarse antes de cualquier despliegue comercial.
- El repositorio es privado y no registra descargas ni likes, por lo que la disponibilidad y el soporte no estan garantizados.
- La ejecucion es solo en CPU: no hay kernels de dispositivo para este tipo de modelo en XRT.
- La variante de 3 bits usa calibracion en el redondeo; no se documenta la perdida de calidad frente a q16.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XformAI-india/gpt_bigcode-santacoder-xrt
- Modelo base: https://huggingface.co/bigcode/gpt_bigcode-santacoder
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
