# Wa1k3r/Qwen4-35B-A3B-LexiSuite-AIO-Image

## Resumen

Qwen4-35B-A3B con LexiSuite es una imagen de arranque USB publicada por el desarrollador independiente Wa1k3r que incluye, empaquetado y listo para ejecutar, un modelo Qwen4-35B-A3B cuantizado junto con una pila de software propia escrita en Rust. El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, desarrollado originalmente por Alibaba Qwen. La aportacion de este repositorio no es el modelo en si, sino la cuantizacion propietaria (IQ4_XS para las matrices de expertos, Q6_K y Q8_0 para el tronco denso) y su integracion en un sistema operativo arrancable.

El objetivo del autor es eliminar toda friccion de despliegue: se escribe la imagen en un pendrive de 64 GB o mas, se arranca un PC desde el y se accede a un panel web local donde el modelo ya esta cargado. La pila incluye LexiOS (Linux 7.4-rc6 con LexiKernel), el motor de inferencia LexiEngine, el panel de control LexiPanel, el agente LexiAgent y los modelos de voz Kokoro (salida) y Moonshine (entrada), todo en Rust y orientado explicitamente a GPUs AMD RDNA3 como la RX 7900 XTX.

Es relevante ahora por dos motivos: demuestra una via de inferencia local de un MoE de 35B en una GPU de consumo de 24 GB con contexto completo de 262.144 tokens, y publica mediciones de fidelidad de cuantizacion (divergencia KL frente al checkpoint BF16) que permiten comparar objetivamente su fichero con el de Unsloth. No obstante, el repositorio tiene cero descargas y cero likes en el momento de la consulta, y el propio autor califica los binarios como builds de desarrollo no cualificados para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (aproximado, segun denominacion del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun denominacion del modelo base) |
| Longitud de contexto | 262.144 tokens (cargado y probado a contexto completo en la imagen) |
| Tipos de cuantizacion | IQ4_XS (matrices gate y up de expertos), Q6_K (36 de 40 matrices down de expertos), Q8_0 (tronco denso, embeddings y bloque draft), IQ4_NL (tabla n-gram) |
| Idiomas soportados | Ingles (unico idioma declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 34,93 GB dentro de la imagen) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite ejecutar un modelo de esa escala con un coste computacional por token comparable al de un modelo denso de 3B. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esa informacion corresponderia a la documentacion oficial de Qwen, no a este repositorio.

La innovacion tecnica documentada aqui es la cuantizacion: el autor genera su propio fichero GGUF con la herramienta `lexi-engine-quantize` a partir del checkpoint BF16 y aplica una mezcla granular (IQ4_XS en las matrices de expertos mas sensibles, Q6_K en las down, Q8_0 en el tronco denso y los embeddings). Ademas, el fichero incluye un bloque draft y una tabla n-gram IQ4_NL, lo que sugiere decodificacion especulativa integrada en el motor. La validacion se hizo comparando la distribucion de siguiente token de 3.052 posiciones en 12 ventanas de texto reservadas contra el checkpoint BF16 original.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con ventana de 262.144 tokens.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), aunque la model card no detalla el modulo de vision.
- Llamada a herramientas: el autor reporta 90 de 90 peticiones estructuradas resueltas con la llamada correcta a la herramienta en la version `f13f84e`, y 6 de 6 en las pruebas sobre RX 7900 XTX.
- Comportamiento agentico mediante LexiAgent, integrado en la pila.
- Entrada y salida de voz en el panel de chat mediante Moonshine (reconocimiento) y Kokoro (sintesis).
- Ajuste fino: LexiEngine entrena adaptadores de bajo rango (LoRA) sobre ficheros de modelo empaquetados con su propio codigo.
- Capacidades multilingues limitadas: solo se declara ingles.

## Casos de uso

- Evaluacion de modelos MoE en hardware de consumo: arrancar la imagen en un equipo con RX 7900 XTX permite medir latencia real de un MoE de 35B con contexto completo sin montar un entorno de inferencia desde cero.
- Laboratorio de cuantizacion: el repositorio publica metodologia de divergencia KL y comparacion con el fichero de Unsloth, util para quien investigue el impacto de esquemas IQ4_XS frente a Q6_K/Q8_0 en modelos MoE.
- Asistente local con privacidad estricta: al ejecutarse integramente en el equipo y sin nube, encaja en entornos donde el texto no puede salir de la maquina, como documentacion interna o analisis de datos sensibles.
- Automatizacion con herramientas: las pruebas de tool calling al 100% en peticiones estructuradas permiten usarlo como backend de agentes que invocan APIs locales mediante llamadas estructuradas.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y una cache `q4_0h` para claves y valores, es viable resumir o consultar expedientes extensos en una sola pasada.
- Demostraciones y formacion: una imagen USB autoconfigurada simplifica talleres y pruebas de concepto donde no se quiere invertir tiempo en instalar CUDA, ROCm o gestores de modelos.
- Interaccion por voz en puesto de trabajo: la combinacion de Moonshine y Kokoro en el panel permite dictado y respuesta hablada sin servicios externos.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Lo que si aporta son metricas de fidelidad de cuantizacion y de validacion funcional:

| Metrica | LexiSuite (este fichero) | Unsloth UD-IQ4_XS |
|---|---|---|
| Tamano del fichero | 34,93 GB | 32,04 GB |
| Divergencia KL media frente a BF16 | 0,0246 (IC 95%: 0,0219-0,0271) | 0,0284 (IC 95%: 0,0250-0,0317) |
| Mismo token top que BF16 | 94,20% | 94,46% |
| Metodo | 12 ventanas reservadas, 3.052 posiciones, motor LexiEngine | mismo metodo |

El autor senala que la diferencia de KL a favor de su fichero es de 0,0038, equivalente a 2,5 veces el error estandar entre ventanas, mientras que la coincidencia de token top no es distinguible estadisticamente y su fichero ocupa un 9% mas. En pruebas funcionales sobre RX 7900 XTX: 62 de 62 peticiones respondidas en las rutas de chat, respuestas y mensajes; 6 de 6 llamadas a herramientas devueltas como llamadas estructuradas; prompts de hasta 51.244 tokens atendidos; 25,0 GB de memoria de tarjeta en uso tras la carga con contexto completo y sin fallback a memoria host.

## Requisitos de hardware

- VRAM estimada: 25,0 GB en uso tras cargar con contexto de 262.144 tokens y cache `q4_0h`, segun la medicion del autor en RX 7900 XTX (24 GB). El fichero pesa 34,93 GB, por lo que sin compresion de cache o con fallback a memoria host no cabe en 24 GB.
- GPU probada: AMD Radeon RX 7900 XTX (RDNA3, 24 GB), con el binario de motor incluido en la imagen.
- GPU recomendadas: RX 7900 XTX como minimo validado; tarjetas con 32 GB o mas (por ejemplo, gama profesional AMD o NVIDIA A100/H100) darian margen holgado, aunque no hay pruebas publicadas en ellas.
- Cabe en GPU de consumo: si, en RX 7900 XTX con la configuracion exacta documentada; en tarjetas de 16 GB o menos no hay datos y probablemente requiera fallback a memoria host.
- Opciones de despliegue: la via soportada es la imagen USB con LexiEngine y LexiPanel (HTTPS en la entrada Linux). El fichero es GGUF, por lo que en teoria es compatible con llama.cpp u Ollama, pero el autor no lo garantiza ni lo ha probado fuera de su motor.
- Latencia y throughput: no disponibles; el autor no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (LexiSuite, este repo) | 35B totales / 3B activos | 262.144 | Apache 2.0 | Imagen USB de 36 GB; fichero GGUF no publicado por separado | Cuantizacion propia con KL 0,0246; solo ingles declarado |
| Qwen4-35B-A3B (Unsloth UD-IQ4_XS) | 35B totales / 3B activos | no disponible en esta ficha | Apache 2.0 (heredada del base) | Fichero GGUF descargable en Hugging Face | 32,04 GB; KL 0,0284 medido por el autor de este repo |
| Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos | no disponible en esta ficha | Apache 2.0 | Checkpoint en Hugging Face | Referencia de fidelidad; requiere mucha mas VRAM |

No se dispone de datos de benchmarks estandar para establecer comparaciones de calidad con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Madurez: cero descargas y cero likes; el autor describe los binarios como builds de desarrollo no cualificados para produccion.
- Idiomas: solo se declara ingles, lo que limita su uso en castellano sin evaluacion previa.
- Licencia: Apache 2.0 permite uso comercial, pero la imagen incluye componentes propios (LexiOS, LexiEngine, LexiPanel, LexiAgent, Kokoro, Moonshine) cuyas licencias deben revisarse por separado; la model card remite a una seccion de licencias que no se detalla aqui.
- Secure Boot: la imagen esta firmada con un certificado de desarrollo, no con una clave de produccion; el arranque con Secure Boot activo puede requerir enrolar dicha clave.
- Distribucion: el fichero GGUF no se publica por separado; hay que descargar 36 GB de imagen y escribirla en un pendrive de 64 GB como minimo.
- Hardware: validado unicamente en RX 7900 XTX; no hay pruebas en NVIDIA ni en GPUs con menos de 24 GB.
- Riesgo de alucinacion: inherente al modelo base; no se documentan evaluaciones de veracidad.
- Sesgos: no se documenta ninguna evaluacion de sesgos en la model card.
- Integracion: aunque el formato es GGUF, el autor no garantiza el funcionamiento en motores distintos de LexiEngine.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wa1k3r/Qwen4-35B-A3B-LexiSuite-AIO-Image
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de Unsloth para comparar: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Guia de inicio de LexiSuite: https://lexipanel.com/docs/Getting-Started.html
- Pagina del modelo en la guia: https://lexipanel.com/docs/LexiEngine-Qwen4.html
- Notas de version: https://github.com/W61k3r/LexiSuite-Releases/wiki/Release-Notes
- Benchmarks del motor: https://github.com/W61k3r/LexiSuite-Releases/wiki/Benchmarks
