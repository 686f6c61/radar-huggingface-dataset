# Phoonnx/f5tts-ar_dz-habibi_alg-graphemes

## Resumen

f5tts-ar_dz-habibi_alg-graphemes es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura F5-TTS, desarrollado originalmente por SWivid y empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo esta especializado en arabe argelino (ar-DZ) y forma parte de la coleccion Habibi-TTS, concretamente de la rama Specialized/ALG orientada al dialecto argelino. Resuelve la necesidad de sintesis de voz en un dialecto arabe concreto que los modelos multilingues genericos suelen cubrir de forma deficiente, ofreciendo pesos ONNX listos para inferencia en CPU.

El empaquetado de Phoonnx incluye grafos preprocesados y de decodificacion separados, ademas de una variante cuantizada a int8 que reduce el tamano del repositorio de 1.453,5 MB a 483,4 MB y mejora el factor de tiempo real de 17,050 a 7,258 en CPU. El modelo acepta caracteres del texto como entrada (front end basado en grafemas) y esta publicado bajo licencia Apache-2.0. Es relevante para despliegues en produccion sobre hardware modesto, entornos OVOS y aplicaciones que requieran TTS local sin GPU.

Con 1,9 GB de repositorio y soporte exclusivo para arabe argelino, el modelo se posiciona como una pieza especializada dentro del ecosistema F5-TTS, no como un modelo generalista. Su interes principal reside en la combinacion de dialecto especifico, licencia permisiva y optimizacion ONNX para inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | F5-TTS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, int8 (cuantizacion dinamica de onnxruntime sobre nodos MatMul y Gemm) |
| Idiomas soportados | ar-DZ (arabe argelino) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx, F5_Preprocess.onnx, F5_Decode.onnx; variantes int8) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura F5-TTS, un sistema de sintesis de voz basado en flow matching con un transformer de difusion, segun la denominacion del proyecto original de SWivid. El empaquetado de Phoonnx separa la inferencia en tres grafos ONNX: preprocesamiento (F5_Preprocess), modelo principal (model) y decodificacion (F5_Decode), lo que permite ejecutar cada etapa de forma independiente en onnxruntime. La variante int8 se genero mediante cuantizacion dinamica de onnxruntime aplicada exclusivamente a los nodos MatMul y Gemm, manteniendo el resto de la grafica en fp32.

El front end de texto utiliza un GraphemePhonemizer de la libreria scriptconv, es decir, el modelo consume caracteres del texto directamente en lugar de una representacion fonetica intermedia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no detalla innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz a partir de texto en arabe argelino (ar-DZ).
- Entrada basada en grafemas: el texto se normaliza y convierte mediante scriptconv sin necesidad de un fonemizador especifico del dialecto.
- Inferencia en CPU con factores de tiempo real de 17,050 (fp32) y 7,258 (int8) sobre un AMD Ryzen 5 7600 con 4 hilos.
- Variante int8 con calidad validada: la distancia mel-cepstral del audio int8 respecto al fp32 es 1,17 veces la distancia entre dos ejecuciones fp32, lo que indica una degradacion controlada.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Soporte de ejecucion via onnxruntime en Python a traves de la libreria phoonnx.
- No se documentan capacidades de clonacion de voz, control de emocion, tool calling ni razonamiento multi-paso, por tratarse de un modelo TTS.

## Casos de uso

- Asistentes de voz locales para hablantes de arabe argelino: el modelo sintetiza respuestas en el dialecto del usuario sin depender de servicios en la nube, con inferencia en CPU y un factor de tiempo real de 7,258 en int8 que permite generar audio mas rapido que la reproduccion en tiempo real.
- Integracion en OVOS: mediante el plugin ovos-tts-plugin-phoonnx y la configuracion de mycroft.conf, se puede seleccionar la voz habibi/ar-alg para asistentes de escritorio o dispositivos embebidos.
- Lectura de contenido en aplicaciones moviles o de escritorio: el tamano de 483,4 MB en int8 y la memoria pico de 1.132 MiB permiten empaquetar el modelo en aplicaciones con recursos limitados.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz en arabe argelino para lectores de pantalla, con inferencia local que preserva la privacidad del contenido.
- Generacion de audiolibros o contenido narrado en dialecto argelino: el modelo permite procesar lotes de texto por lotes en CPU sin GPU dedicada.
- Sistemas de anuncios o avisos automatizados en entornos con hardware modesto: el factor de tiempo real y la memoria pico de 2.745 MiB en fp32 o 1.132 MiB en int8 facilitan el despliegue en servidores de gama baja o mini-PC.
- Prototipado de interfaces conversacionales en arabe argelino: la licencia Apache-2.0 permite integrar el modelo en productos comerciales sin restricciones de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente proporciona metricas de eficiencia:

| Precision | Tamano | Memoria pico | Factor de tiempo real |
|---|---|---|---|
| fp32 | 1.453,5 MB | 2.745 MiB | 17,050 |
| int8 | 483,4 MB | 1.132 MiB | 7,258 |

Las mediciones se realizaron en un AMD Ryzen 5 7600 con 4 hilos, con el factor de tiempo real definido como el tiempo de sintesis dividido por la duracion del audio (mediana de 3 ejecuciones). Un valor menor indica mayor velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el escenario documentado, ya que el modelo se ejecuta en CPU mediante onnxruntime. La memoria pico residente es de 2.745 MiB en fp32 y 1.132 MiB en int8.
- GPU recomendadas: no disponible; la model card solo documenta ejecucion en CPU.
- Cabe en GPU de consumo: no se documenta soporte GPU, aunque al ser ONNX podria ejecutarse en GPU mediante onnxruntime con los proveedores de ejecucion correspondientes, sin datos de rendimiento publicados.
- Opciones de despliegue: libreria phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS, onnxruntime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput: factor de tiempo real de 17,050 en fp32 y 7,258 en int8 sobre AMD Ryzen 5 7600 con 4 hilos; el int8 es aproximadamente 2,35 veces mas rapido que el fp32 en la misma maquina.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Contexto | Rendimiento |
|---|---|---|---|---|---|---|
| f5tts-ar_dz-habibi_alg-graphemes | F5-TTS | ar-DZ | Apache-2.0 | ONNX (fp32, int8) | no disponible | RTF 7,258 (int8, CPU) |
| F5-TTS base (SWivid) | F5-TTS | multiidioma | CC-BY-NC-4.0 (segun proyecto original) | safetensors, ONNX (segun empaquetado) | no disponible | no disponible |
| Habibi-TTS Unified / SAU / UAE | F5-TTS | arabe (variantes) | CC-BY-NC-SA-4.0 | no disponible | no disponible | no disponible |

La comparativa se limita a variantes del mismo proyecto F5-TTS y Habibi-TTS, ya que no se dispone de datos de otros modelos TTS de arabe argelino en la informacion proporcionada. El modelo aqui descrito destaca por su licencia Apache-2.0 frente a las variantes Unified, SAU y UAE del repositorio Habibi-TTS, que quedan cubiertas por CC-BY-NC-SA-4.0.

## Limitaciones y advertencias

- El modelo solo soporta arabe argelino (ar-DZ); no se debe esperar calidad en otros dialectos arabes ni en otros idiomas.
- No se han publicado evaluaciones subjetivas de calidad (MOS) ni benchmarks estandar de TTS, por lo que la calidad percibida no esta cuantificada.
- La cuantizacion int8 introduce una degradacion medible: la distancia mel-cepstral respecto al fp32 es 1,17 veces la variabilidad entre ejecuciones fp32, lo que puede ser audible en algunos casos.
- La licencia Apache-2.0 aplica a este modelo concreto (rama ALG), pero el repositorio upstream Habibi-TTS contiene otros modelos bajo CC-BY-NC-SA-4.0; es necesario verificar la licencia de cada variante antes de su uso comercial.
- Riesgo de alucinacion o artefactos en la sintesis: no se documentan mecanismos de mitigacion ni evaluaciones de robustez ante entradas atipicas.
- No se documentan sesgos de genero, edad o prosodia del habla sintetizada.
- El rendimiento se ha medido exclusivamente en CPU (AMD Ryzen 5 7600); no hay datos de latencia en otras plataformas.
- El front end basado en grafemas no realiza conversion fonetica especifica del dialecto, lo que puede afectar a la pronunciacion de palabras ambiguas o prestamos linguisticos.
- No se documenta soporte para clonacion de voz ni control de estilo, emocion o velocidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/f5tts-ar_dz-habibi_alg-graphemes
- Repositorio upstream Habibi-TTS (rama ALG): https://huggingface.co/SWivid/Habibi-TTS/tree/main/Specialized/ALG
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion F5-TTS empaquetada por Phoonnx: https://huggingface.co/collections/Phoonnx/f5-tts-6af8ea7f407234f6f1f08b30
