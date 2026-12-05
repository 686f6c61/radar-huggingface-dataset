# tomas123123/Qwen4-35B-A3B-abliterated-Strata-trunk40-Q8

## Resumen

Qwen4-35B-A3B-abliterated-Strata-trunk40-Q8 es un artefacto de conversión publicado por el usuario tomas123123 a partir del modelo Qwen4-35B-A3B en su variante abliterated (sin censura), originalmente distribuida en formato GGUF por SC117 y derivada del repositorio de unsloth. No se trata de un modelo entrenado desde cero ni de un fine-tune: es un paquete de pesos reempaquetados para el motor de inferencia propietario Strata (versión 0.1.74.2, Windows x86-64), que no es compatible con llama.cpp, vLLM ni otros runners convencionales.

El modelo base es un Mixture of Experts de Qwen con 56,82 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, distribuidos en 256 expertos, con atención QSA, hyper-connections y una capacidad posicional de 262.144 tokens. La variante abliterated elimina los mecanismos de rechazo del modelo original, lo que cambia por completo el perfil de seguridad de las respuestas.

La relevancia de esta ficha es acotada: el paquete demuestra una técnica de despliegue de un MoE grande en hardware de consumo (2×RTX 3090 + 1×RTX 3060) mediante caché de expertos en VRAM y streaming desde RAM/disco, con decodificación especulativa vía un drafter MTP. Sin embargo, su utilidad práctica está limitada por la dependencia total del motor Strata y por la ausencia de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForConditionalGeneration), atención QSA, hyper-connections, 40 capas trunk + bloque MTP |
| Parametros totales | 56,82 mil millones (modelo base) |
| Parametros activos | Aproximadamente 3 mil millones por token (256 expertos) |
| Longitud de contexto | 262.144 tokens (capacidad posicional del modelo base) |
| Tipos de cuantizacion | Q8_0 en expertos (bytes originales), conversión Q8_0→BF16 en 222 tensores densos, F32→BF16 en 80 tensores; formato propietario Strata |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF trunk40 + native pack Strata (dense.bin, experts.bin, index.txt), MTP runtime separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 256 expertos por capa y enrutamiento disperso que activa aproximadamente 3 mil millones de parámetros por token sobre un total de 56,82 mil millones. Incorpora atención QSA (una variante de atención con compresión de KV), hyper-connections para el flujo residual y un bloque MTP (multi-token prediction) que actúa como drafter para decodificación especulativa. La ventana de contexto alcanza los 262.144 tokens.

Este repositorio no entrena ni ajusta el modelo: parte del GGUF abliterated de SC117 (a su vez derivado de unsloth), lo corta en una vista de 40 capas trunk y lo reempaqueta para el motor Strata. La conversión es mayoritariamente sin pérdida: el corte de tensores es un subconjunto exacto de los bytes de origen y los expertos conservan sus bytes Q8_0 originales. El único punto con pérdida es la conversión de 222 tensores de Q8_0 a BF16, con un error absoluto máximo de 0,0039. El drafter MTP se reordena a la disposición `fc_*` del motor sin alterar los cálculos, y el perfil de expertos se rellena de forma uniforme (40×256) sin calibrar con trazas reales.

## Capacidades

- Generación de texto en inglés y chino, con razonamiento multi-paso y modo thinking (etiquetas think) según el comportamiento del modelo base.
- Razonamiento matemático y generación de código heredados del modelo Qwen4-35B-A3B original.
- Decodificación especulativa integrada mediante el drafter MTP, con tasas de aceptación medidas entre el 62,9 % y el 75,7 % en las pruebas del autor.
- Caché de expertos en VRAM con política automática y streaming desde RAM/disco para los expertos no residentes.
- Servidor compatible con la API de OpenAI (`/v1/chat/completions`) y la API de Anthropic (`/v1/messages`).
- Variante abliterated: el modelo base ha sido modificado para eliminar los mecanismos de rechazo, por lo que responde a solicitudes que el modelo original declinaría.
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Despliegue de un MoE de 56,8 B en hardware de consumo: el paquete permite servir el modelo en 2×RTX 3090 + 1×RTX 3060 manteniendo 13,67 GiB de expertos en VRAM y el resto en RAM, algo inviable con un despliegue denso convencional.
- Investigación sobre decodificación especulativa: el drafter MTP incluido y las tasas de aceptación registradas (hasta 75,7 %) permiten estudiar el impacto de la especulación en el throughput real de un MoE.
- Evaluación de técnicas de caché de expertos: el perfil uniforme 40×256 y las métricas de hit rate (86-92 % en las pruebas) sirven como referencia para comparar estrategias de enrutamiento y calibración con trazas.
- Procesamiento de documentos largos en inglés o chino: con 262.144 tokens de contexto y KV en int8 con streaming (98,5 % de hit rate en el autor), es adecuado para resúmenes y análisis de corpus extensos.
- Estudio de modelos abliterated: permite analizar el comportamiento de un MoE sin mecanismos de rechazo en entornos controlados de investigación sobre seguridad y alineamiento.
- Reproducción de pipelines de conversión GGUF a formatos propietarios: la receta incluida (tres scripts, logs y configuraciones) documenta el proceso completo de corte, empaquetado y reordenación del drafter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor únicamente reporta mediciones de inferencia en su máquina (2×RTX 3090 + 1×RTX 3060, 128 GiB RAM):

| Metrica | Valor medido |
|---|---|
| Carga de expertos | 31,88 GiB a 3,32 GiB/s (23 s) |
| Caché de expertos en VRAM | 4.392 slots / 13,67 GiB |
| VRAM del drafter MTP | 1.957 MiB |
| KV en RAM (K/V) | 2,58 GiB fijados |
| Hit rate de KV en contexto largo | 98,5 % |
| Throughput de generación (prompt 59.212 tok) | 118,7 tok/s |
| Throughput de generación (prompt 62.121 tok) | 136,1 tok/s |
| Throughput de prefill | 325,6-641,7 tok/s |
| Aceptación especulativa | 62,9-75,7 % |
| Hit rate de caché de expertos | 83,2-92,7 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 15,6 GiB para el drafter MTP (1.957 MiB) más la caché de expertos (13,67 GiB), con 512 MiB de reserva; el resto de expertos (31,88 GiB) reside en RAM o disco.
- RAM: 128 GiB en la máquina de referencia, con 2,58 GiB adicionales fijados para K/V.
- GPU recomendadas: RTX 3090 (sm_86) es la única configuración validada; no se ha probado en Blackwell ni en Linux.
- Cabe en GPU de consumo: sí, pero solo mediante la arquitectura de caché de expertos del motor Strata; no es un despliegue monolítico en una sola GPU de 24 GB.
- Opciones de despliegue: exclusivamente `strata.exe` (Strata 0.1.74.2, Windows x86-64). llama.cpp, vLLM, TGI, Ollama y NInfer no pueden leer este formato.
- Latencia y throughput: 97-136 tok/s de generación y 325-641 tok/s de prefill según la longitud del prompt, con dependencia fuerte del hit rate de expertos y del ancho de banda de RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Strata-trunk40-Q8 | 56,82 B totales / ~3 B activos | 262.144 | Strata nativo (propietario) | Apache 2.0 | Solo motor Strata en Windows |
| Qwen/Qwen4-35B-A3B | 56,82 B totales / ~3 B activos | 262.144 | safetensors, GGUF | Apache 2.0 | Hugging Face, ecosistema estándar |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 56,82 B totales / ~3 B activos | 262.144 | GGUF (llama.cpp) | Apache 2.0 | llama.cpp y derivados |
| unsloth/Qwen4-35B-A3B-GGUF | 56,82 B totales / ~3 B activos | 262.144 | GGUF (llama.cpp) | Apache 2.0 | llama.cpp y derivados |

La diferencia principal frente a las alternativas no es de capacidades del modelo, sino de empaquetado: este repositorio ofrece un rendimiento medido en hardware de consumo a cambio de quedar atado a un motor cerrado y a una única plataforma.

## Limitaciones y advertencias

- Solo funciona con el motor Strata; no es portable a llama.cpp, vLLM ni ningún runner estándar.
- Validado únicamente en Windows con sm_86 (RTX 3090); Linux y Blackwell no se han probado.
- El rendimiento depende críticamente del ancho de banda de RAM y del hit rate de expertos; los expertos fríos que caen a caché de fichero degradan la velocidad de forma notable.
- La conversión Q8_0→BF16 de 222 tensores introduce un error máximo de 0,0039; no es apta para escenarios que exijan equivalencia bit a bit con el modelo original.
- El perfil de expertos es uniforme y no está calibrado con trazas reales, lo que deja margen de mejora en el hit rate.
- El modelo es abliterated: no aplica los mecanismos de rechazo del original y puede generar contenido dañino; la responsabilidad de uso recae en el usuario pese a la licencia Apache 2.0.
- Solo soporta inglés y chino; no se documenta cobertura multilingüe adicional.
- Riesgo de alucinación inherente al modelo base, sin evaluaciones de seguridad publicadas para esta variante.
- El repositorio no redistribuye la tabla PLE necesaria para ejecutar el modelo (segundo fragmento del GGUF de SC117), que debe descargarse por separado.

## Enlaces

- Repositorio del modelo: https://huggingface.co/tomas123123/Qwen4-35B-A3B-abliterated-Strata-trunk40-Q8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF abliterated de origen: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- GGUF de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
