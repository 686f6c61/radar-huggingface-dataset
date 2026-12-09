# thefinalboss/Base9-Mini

## Resumen

Base9-Mini es un modelo de lenguaje de 3.836.021.856 parametros derivado de microsoft/Phi-4-mini-instruct (licencia MIT) mediante una tecnica de cuantizacion no convencional: en lugar de almacenar los pesos en base 2 (binario), los codifica como digitos en base 9 (0-8) empaquetados a 20 digitos por palabra de 64 bits, alcanzando 3,375 bits por peso. El autor, thefinalboss, publica el resultado como un artefacto de investigacion en formato GGUF, con un archivo de 2.021.013.600 bytes (4,20 bits por peso efectivos).

La innovacion central es un hallazgo empirico: la cuantizacion pura en base 9 degrada por completo la capacidad de generar lenguaje del modelo base (degenera en repeticiones sin sentido). El autor identifico que el dano se concentra en el tensor de embeddings/head atado (`token_embd.weight`) y lo restauro a Q8_0, manteniendo el resto de 128 tensores en B9_0. El resultado es un modelo hibrido que responde preguntas, razona paso a paso y escribe codigo Python funcional, verificado ejecutando el codigo generado.

La relevancia es doble: por un lado, explora los limites de la cuantizacion extrema (por debajo de 4 bits por peso) sobre un modelo pequeno; por otro, documenta con rigor un caso donde la perplexidad como metrica falla como prueba de calidad, apostando por generacion libre reproducible. El modelo esta pensado como artefacto de investigacion, no como motor de inferencia rapido: en CPU rinde aproximadamente 0,2-0,5 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Phi-4-mini-instruct) |
| Parametros totales | 3.836.021.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Phi-4-mini-instruct) |
| Tipos de cuantizacion | B9_0 (base 9, 3,375 bits por peso) para 128 tensores; Q8_0 para `token_embd.weight`; F32 para 67 tensores |
| Idiomas soportados | en, fr |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo unico de 2.021.013.600 bytes, dividido en 8 partes de 256 MiB en el repo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de microsoft/Phi-4-mini-instruct, un transformer decoder-only de 3.836.021.856 parametros con embeddings y head de salida atados. Base9-Mini no reentrena ni ajusta los pesos del modelo base: es una reclasificacion byte a byte de los pesos existentes. La cuantizacion B9_0 empaqueta digitos en base 9 (0-8) a 20 digitos por palabra de 64 bits, lo que produce 3,375 bits por peso en los 128 tensores cuantizados con este esquema. El tensor `token_embd.weight` se mantiene en Q8_0 y 67 tensores permanecen en F32, dando un promedio de 4,20 bits por peso.

No hay datos de entrenamiento nuevos, RLHF ni DPO en la informacion proporcionada; el modelo hereda el entrenamiento del base. La innovacion tecnica documentada es el diagnostico por sustitucion: el autor reemplazo familias de pesos una a una hasta aislar que el dano de la cuantizacion pura en base 9 se concentra en el tensor de embeddings/head atado, y que restaurar solo ese tensor a 8 bits recupera la capacidad de generar lenguaje. El tokenizer mantiene la plantilla de chat nativa de Phi-4 verbatim. Adicionalmente existe un adaptador de bucle de identidad (`adapter/Base9-Mini-loop-identity.gguf`, 39 MB) que solo funciona bajo el runtime PyTorch del fork y no modifica el esqueleto de pesos.

## Capacidades

- Generacion de texto conversacional en ingles y frances (los dos idiomas declarados).
- Razonamiento aritmetico y de sentido comun: resuelve `17 + 25` = 42 y calcula velocidad media de 60 km en 45 min = 80 km/h en generacion codiciosa.
- Generacion de codigo Python funcional: escribe funciones para Fibonacci, inversion de cadenas y suma de numeros pares, verificadas ejecutando el codigo.
- Razonamiento paso a paso bajo la plantilla de instrucciones nativa de Phi-4.
- Identidad propia ("Base9-Mini") solo cuando se activa el adaptador de bucle v7, en 6 de 6 configuraciones probadas (frances e ingles, formato plano e instruccion, dos valores de omega).
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de pensamiento extendido en la informacion disponible.
- No se documenta soporte de agentes multi-paso mas alla del razonamiento encadenado basico.

## Casos de uso

- Investigacion en cuantizacion extrema: sirve como caso de estudio reproducible para medir el impacto de esquemas sub-4-bit sobre modelos pequenos, con hashes SHA-256 y comandos de verificacion incluidos en la model card.
- Validacion de codigo generado en entornos de bajo recurso: el modelo produce funciones Python que se pueden extraer y ejecutar para comprobar correccion, como demuestran las pruebas de Fibonacci, inversion de cadenas y suma de pares.
- Docencia sobre formatos de pesos y empaquetado: el empaquetado base 9 a 20 digitos por palabra de 64 bits es un ejemplo concreto para explicar representaciones numericas no binarias en modelos de lenguaje.
- Pruebas de identidad y personalidad de modelos: el adaptador de bucle permite experimentar con inyeccion de identidad sin tocar los pesos, util para estudiar como se atribuye nombre y comportamiento a un modelo.
- Evaluacion de metricas de calidad: el proyecto documenta que la perplexidad puede recuperarse mientras la generacion libre sigue muerta, lo que lo convierte en material para discutir protocolos de evaluacion.
- Experimentos de razonamiento aritmetico en frances e ingles: el modelo responde correctamente a problemas canonicos en ambos idiomas, util para comparar rendimiento entre lenguas en un mismo checkpoint.

## Benchmarks y rendimiento

Los datos disponibles son pruebas de generacion libre ejecutadas por el autor, no benchmarks estandarizados como MMLU o HumanEval.

| Prueba | Protocolo | Resultado |
|---|---|---|
| Razonamiento canonico: `17 + 25` y 60 km en 45 min | greedy, `-n 128`, plantilla nativa Phi-4, fork `llama-completion` | 42 y 80 km/h correctos |
| Fibonacci F(10) | temp 0.7 semilla 42 y greedy, `-n 512` | codigo ejecuta e imprime 55 en ambas pasadas |
| Invertir `'hello'` | temp 0.7 semilla 42 y greedy, `-n 512` | codigo ejecuta e imprime `'olleh'` en ambas pasadas |
| Suma de pares en `[1..6]` | temp 0.7 semilla 42 y greedy, `-n 512` | codigo ejecuta e imprime 12 en ambas pasadas |
| Identidad con adaptador v7 | greedy, adaptador activo, plano e instruccion, omega 0.3 y 0.0 | responde "Base9-Mini" en 6/6 configuraciones |
| Canonico con adaptador v7 (omega 0.0) | greedy, adaptador activo | 42 y 80 correctos |
| Canonico con adaptador v7 (omega 0.3) | greedy, adaptador activo | 42 y 80 correctos |
| Fibonacci con adaptador v7 (omega 0.3 y 0.0) | greedy, codigo extraido y ejecutado | codigo correcto, imprime 55 |

Datos de archivo: 196 tensores (1 Q8_0, 128 B9_0, 67 F32), 4,20 bits por peso, SHA-256 `b80d81ddd0b6d0dd0b014956fb01a04b4b744f79076b4722647cc94fe3d31c55`.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 2,02 GB; la inferencia cabe en CPU sin GPU y en cualquier GPU consumer con 4 GB o mas de VRAM si el fork lo soporta.
- GPU recomendadas: no se especifican en la informacion; el autor indica que no se necesita GPU y que las pruebas se hicieron en CPU de 4 nucleos.
- Cabe en GPU consumer: si, por tamano de archivo (2,02 GB) cabe en tarjetas de 4 GB o mas, aunque el autor no documenta soporte GPU del fork.
- Opciones de despliegue: fork propio de llama.cpp (`llama-completion`) con ruta escalar para base 9; el adaptador de identidad requiere el runtime PyTorch del fork. No se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp estandar para el esquema B9_0.
- Latencia y throughput: aproximadamente 0,2-0,5 tok/s en CPU de escritorio de 4 nucleos, segun el autor. Es un artefacto de investigacion, no un motor de inferencia rapido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Base9-Mini | 3.836.021.856 | no disponible | B9_0 + Q8_0 + F32 (4,20 bits/peso) | MIT | GGUF |
| microsoft/Phi-4-mini-instruct | 3.836.021.856 | no disponible en la informacion | original en safetensors | MIT | safetensors |
| Modelos GGUF convencionales de Phi-4-mini (Q4_K_M, Q8_0) | 3.836.021.856 | no disponible | 4-8 bits por peso | MIT | GGUF |

La comparativa se limita al modelo base y a sus cuantizaciones estandar, porque la informacion proporcionada no incluye otros modelos de la misma categoria con datos verificables. No se dispone de resultados de benchmarks comparativos entre Base9-Mini y alternativas.

## Limitaciones y advertencias

- La cuantizacion pura en base 9 no genera lenguaje: degenera en repeticiones tipo `211717 bScOScO...` durante 511 tokens sin dar respuesta. Solo el hibrido con el head en Q8_0 funciona.
- El modelo puede escribir comentarios incorrectos sobre codigo correcto: en una ejecucion a temperatura 0.7 anoto "This will print 6" sobre codigo que imprimia 12. Hay que verificar el codigo, no la prosa.
- La identidad "Base9-Mini" reside en el adaptador de bucle, no en los pesos. Sin el adaptador, el modelo se identifica como Phi, una variante de Microsoft.
- La generalizacion del adaptador a recurrencias no vistas es parcial: 3 de 5 sondas retenidas pasan (Lucas y el problema de las escaleras), pero la forma cerrada de Lucas y la recurrencia de desarreglos fallan.
- El autor no ofrece cifras de perplexidad como prueba de calidad; la perplexidad se midio tres veces recuperandose mientras la generacion libre seguia muerta.
- Rendimiento muy lento en CPU (0,2-0,5 tok/s), lo que lo inhabilita para produccion interactiva.
- Solo se declaran ingles y frances; no hay evidencia de otros idiomas.
- Licencia MIT heredada del modelo base, sin restricciones comerciales adicionales documentadas, pero el estado de investigacion y el bajo rendimiento desaconsejan uso en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el autor advierte que la prosa puede ser incorrecta aunque el codigo sea correcto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thefinalboss/Base9-Mini
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
