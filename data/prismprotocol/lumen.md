# prismprotocol/lumen

## Resumen

Lumen es un modelo de lenguaje diminuto a nivel de caracter desarrollado por PRISM (prismprotocol.tech). Se trata de un decodificador de estilo GPT con 293.744 parametros, 3 capas, anchura 88 y 4 cabezas de atencion, entrenado desde cero sobre el split de validacion del dataset TinyStories. Su ventana de contexto es de solo 64 caracteres y su vocabulario comprende 65 caracteres.

Su relevancia no reside en el rendimiento, sino en el mecanismo de distribucion: la version cuantizada a int8 se almacena en PRISM Chain, una capa 1 resistente a la cuantica donde cada bloque se firma con ML-DSA-44. La pagina prismprotocol.tech/mind lee el modelo directamente de la cadena, verifica su huella keccak-256 y lo ejecuta en el navegador del usuario mediante un runtime en JavaScript. El objetivo declarado es demostrar un modelo que "vive en cadena" y produce las mismas palabras en cualquier maquina.

Es, por tanto, una pieza de demostracion tecnica y no un asistente general: escribe historias infantiles cortas y sencillas en ingles, carece de ajuste por instrucciones y no tiene entrenamiento de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-style decoder, character level |
| Parametros totales | 293.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 caracteres |
| Tipos de cuantizacion | float32 (pesos completos) e int8 con una escala float32 por fila |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32), binario int8 propio (lumen-int8.bin) |

Datos adicionales de arquitectura: 3 capas, anchura 88, 4 cabezas de atencion, activacion ReLU con LayerNorm y embeddings de entrada y salida compartidos (tied). Vocabulario de 65 caracteres definido en `vocab.json`, donde el caracter `\u0003` marca el fin de una historia. Perdida de validacion: 0,936 nats por caracter.

## Arquitectura y entrenamiento

Lumen es un transformer decoder de estilo GPT a nivel de caracter, con 3 capas, dimension de modelo 88 y 4 cabezas de atencion. Usa ReLU como activacion, LayerNorm y embeddings de entrada y salida compartidos. La eleccion de operaciones simples (ReLU, LayerNorm, softmax) es deliberada: permite que el runtime en JavaScript reproduzca el calculo exactamente con aritmetica de doble precision, sin necesidad de kernels especializados.

El entrenamiento se realizo desde cero durante 12.000 pasos en CPU con el optimizador AdamW y una planificacion de tasa de aprendizaje coseno, sobre el split de validacion de TinyStories (Ronen Eldan y Yuanzhi Li, arXiv:2305.07759). No se indica el numero total de tokens procesados ni la composicion detallada del dataset, ni consta que se aplicara RLHF, DPO ni ningun tipo de ajuste posterior. La perdida de validacion final es de 0,936 nats por caracter.

Como innovacion destacable, la version int8 con una escala float32 por fila se fragmenta y almacena en un contrato de PRISM Chain mainnet, con huella keccak-256 verificable (`0x84d6858f...b900`), lo que permite comprobar la integridad byte a byte del modelo distribuido.

## Capacidades

- Generacion de texto a nivel de caracter en ingles, orientada a historias infantiles cortas y sencillas.
- Continuacion de prompts tipo "Once upon a time, a little fox".
- Token de fin de historia (`\u0003`) para delimitar la salida.
- Ejecucion en navegador mediante runtime JavaScript propio (`lumen.js`), con aritmetica de doble precision.
- Verificacion de integridad del modelo en cadena mediante keccak-256.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente.
- No dispone de capacidades multilingues: solo ingles y solo los 65 caracteres de `vocab.json`.

## Casos de uso

- Demostracion de inferencia verificable en cadena: cargar `lumen-int8.bin` desde el contrato de PRISM Chain, comprobar que la huella keccak-256 coincide con `fingerprint()` y ejecutar el modelo en el navegador, lo que ilustra un flujo de integridad extremo a extremo para modelos pequenos.
- Pruebas de reproducibilidad entre plataformas: al usar solo operaciones simples y doble precision, sirve para validar que una implementacion en Python con PyTorch y otra en JavaScript producen la misma secuencia de caracteres.
- Docencia sobre modelos de lenguaje: con 293.744 parametros, 3 capas y un vocabulario de 65 caracteres, es adecuado para explicar embeddings compartidos, LayerNorm, atencion y decodificacion autoregresiva con numeros manejables.
- Generador de micro-relatos de relleno: integrado en una pagina web, puede producir historias infantiles de pocas lineas siempre que el usuario acepte que el texto es tosco y repetitivo.
- Banco de pruebas de cuantizacion int8 por fila: comparar la salida de `model.safetensors` en float32 con la de `lumen-int8.bin` permite medir el impacto de una cuantizacion simetrica por fila en un modelo muy pequeno.
- Referencia para modelos en dispositivos restringidos: su huella de memoria minima y la ausencia de dependencias pesadas lo hacen util como base para experimentar con inferencia en entornos sin GPU.
- Ejemplo de artifact con licencia MIT almacenado en cadena: puede servir como caso de estudio sobre publicacion y verificacion de pesos en un registro descentralizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de evaluacion aportado es la perdida de validacion de 0,936 nats por caracter sobre TinyStories.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos en float32 (293.744 parametros) y aproximadamente 0,3 MB en int8; el coste real lo domina la sobrecarga del runtime, no el modelo.
- GPU recomendadas: no aplica; el entrenamiento se realizo en CPU durante 12.000 pasos y el modelo se ejecuta en CPU o incluso en el navegador.
- Cabe en cualquier GPU de consumo, e incluso en entornos sin GPU; no requiere acelerador.
- Opciones de despliegue: el script `model.py` con PyTorch y safetensors, el runtime JavaScript `lumen.js` sobre `lumen-int8.bin`, y la pagina web prismprotocol.tech/mind que lee el modelo desde PRISM Chain.
- Latencia y throughput estimados: no disponibles. Con una ventana de 64 caracteres y 3 capas de anchura 88, la generacion es casi instantanea en cualquier hardware, pero no se han publicado cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Nivel de token | Licencia | Distribucion |
|---|---|---|---|---|---|
| Lumen (prismprotocol) | 293.744 | 64 caracteres | Caracter | MIT | Hugging Face + PRISM Chain (int8) |
| TinyStories baseline (Eldan y Li) | no disponible en la informacion | no disponible | Token BPE | no disponible | Paper arXiv:2305.07759 |
| Otros GPT a nivel de caracter | no disponible | no disponible | Caracter | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos entre Lumen y alternativas, por lo que la comparativa se limita a parametros, contexto, nivel de tokenizacion, licencia y forma de distribucion.

## Limitaciones y advertencias

- Solo conoce lo que aparece en historias infantiles cortas; tiende a repetirse y a divagar.
- No tiene conocimientos factuales, no sigue instrucciones y carece de ajuste de seguridad. El propio autor advierte de que no debe usarse para nada importante.
- Solo ingles y solo los 65 caracteres presentes en `vocab.json`.
- La ventana de contexto de 64 caracteres impide mantener coherencia mas alla de unas pocas frases.
- Riesgo alto de alucinacion y de degradacion de la salida fuera del dominio de TinyStories.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; el dataset TinyStories se distribuye bajo CDLA-Sharing-1.0, condicion que conviene revisar si se redistribuyen datos derivados.
- El repositorio no registra descargas ni likes, y el modelo se publico el 30 de diciembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- La cadena PRISM Chain y el contrato asociado son infraestructura del mismo autor; la verificabilidad del modelo depende de su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/prismprotocol/lumen
- Demo en navegador: https://prismprotocol.tech/mind/
- Web del proyecto: https://prismprotocol.tech
- Codigo: https://github.com/prismprotocol-tech/prism
- X: https://x.com/prismprotocolhq
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories: https://arxiv.org/abs/2305.07759
