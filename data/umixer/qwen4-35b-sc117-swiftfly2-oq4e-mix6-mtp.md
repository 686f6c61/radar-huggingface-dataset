# umixer/Qwen4-35B-SC117-Swiftfly2-oQ4e-mix6-mtp

## Resumen

Qwen4-35B-SC117-Swiftfly2-oQ4e-mix6-mtp es una ficha cuantizada de 4 bits (con zonas de 6 y 8 bits) del modelo vision-lenguaje Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 56.823.261.843 parametros totales y aproximadamente 3.000 millones activos por token. El autor de la ficha es el usuario umixer, que parte de los packs de cuantizacion de mlx-community y les superpone dos deltas: la ablacion de la direccion de rechazo SC117 (un P3-LoRA de rango 2 sobre 78 tensores) y el LoRA de brevedad de respuestas Swiftfly 2.0 (rango 16, alfa 32, 620 tensores). El resultado es un checkpoint de 43,08 GB en disco, pensado para ejecutarse en el runtime oMLX sobre Apple Silicon.

La relevancia de esta ficha es doble. Por un lado, demuestra una tecnica de recombinacion a nivel de byte: el ensamblado mix6 se construye copiando sin recuantizar los packs oQ4e-mtp (expertos enrutados de 4 bits, capas 6-33) y oQ6e-mtp (bordes y tronco de 6 bits, esqueleto de 8 bits), con las 3.260 claves verificadas por SHA-256. Sobre esa base se trasplantan los dos deltas mediante recuantizacion que preserva la rejilla (escalas y sesgos congelados, codigos reseleccionados), sin recuantizacion completa.

El modelo conserva la ventana de contexto del modelo base, 984k tokens, y la torre de vision, lo que lo situa en la categoria de modelos vision-lenguaje de contexto largo. La licencia es Apache 2.0, heredada del modelo base. Es una ficha de nicho, con cero descargas en el momento de la consulta, orientada a experimentacion local en Mac y a la investigacion sobre tecnicas de ablacion y edicion de pesos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal GDN, torre de vision y cabeza MTP (qwen4_moe) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3.000 millones (modelo base A3B) |
| Longitud de contexto | 984k tokens (modelo base) |
| Tipos de cuantizacion | oQ4e-mix6: 4 bits/g64 en expertos enrutados (capas 6-33), 6 bits/g64 en bordes y tronco, esqueleto de 8 bits, n-gram de 6 bits/g32; media efectiva 6,065 bits/peso (checkpoint completo) y 5,377 bits/peso (tronco de lenguaje) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 shards, 3.260 claves), libreria mlx; requiere Trust Remote Code |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con aproximadamente 3.000 millones de parametros activos por token, atencion lineal del tipo GDN (gated delta network) y una cabeza de prediccion multitoken (MTP). Incluye una torre de vision que lo habilita para la tarea image-text-to-text. La ficha incorpora ademas una tabla n-gram de 6 bits con granularidad g32, usada para decodificacion especulativa o guiada por n-gramas.

El entrenamiento original del modelo base no se detalla en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO: no disponible). Lo que si documenta la model card es el proceso de construccion de esta ficha. Primero, un ensamblado mix6 por copia de bytes de los packs oQ4e-mtp y oQ6e-mtp de mlx-community, sin recuantizacion. Segundo, el trasplante de dos deltas: la ablacion SC117, un P3-LoRA de rango 2 en F16 con 156 tensores sobre 26 capas (L8-L33), que toca el down de expertos fusionados, el down del experto compartido y las salidas de GDN y atencion; y el LoRA Swiftfly 2.0, de rango 16 y alfa 32 en F32, aplicado en 310 sitios dentro de la zona de 8 bits (quinteto GDN por 30, cuarteto de atencion por 10, triplete del experto compartido por 40). Los expertos enrutados, la cabeza MTP, la tabla n-gram y lm_head quedan intactos. 52 sitios acumulan ambos deltas de forma aditiva. La verificacion reporta 2.330 claves no quirurgicas identicas byte a byte, 620 claves de escala y sesgo congeladas y un coseno de 1,00000 en muestras posteriores al trasplante.

## Capacidades

- Generacion de texto y razonamiento multietapa, heredados del modelo base Qwen4-35B-A3B.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text), gracias a la torre de vision incluida en el pack de 6 bits.
- Procesamiento de contexto largo: hasta 984k tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Decodificacion asistida por cabeza MTP y tabla n-gram, orientada a reducir latencia en generacion.
- Comportamiento sin direccion de rechazo: la ablacion SC117 elimina la direccion de rechazo segun las pruebas de comportamiento del autor (la sonda narrativa entra directamente en la historia).
- Registro conciso: el LoRA Swiftfly 2.0 esta disenado para respuestas breves, lo que modula la verbosidad de salida.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre ablacion de pesos cuantizados: la ficha sirve como caso de estudio reproducible de trasplante de deltas con rejilla congelada, util para quienes estudian edicion de modelos sin recuantizacion completa.
- Analisis de documentos largos con imagenes: con 984k tokens de contexto y torre de vision, se puede alimentar un informe escaneado de cientos de paginas y formular preguntas sobre figuras y tablas concretas.
- Experimentacion local en Apple Silicon: el modo SSD N-gram Offload deja el modelo en unos 23,74 GB residentes, lo que permite ejecutarlo en un Mac con 32-64 GB de memoria unificada.
- Evaluacion de respuestas concisas: el delta Swiftfly 2.0 hace de esta ficha un banco de pruebas para medir el efecto de un LoRA de brevedad sobre la calidad de resumenes y respuestas cortas.
- Estudio de comportamiento sin rechazo: para investigadores que analizan como la ablacion de la direccion de rechazo afecta a la precision factual y al registro, la ficha ofrece una version ya empaquetada y verificada.
- Prototipado de asistentes visuales de bajo consumo: en un portatil con memoria unificada, se puede montar un asistente que describa capturas de pantalla o diagramas tecnicos sin depender de la nube.
- Comparacion de tecnicas de cuantizacion: al conservar la huella byte a byte del pack base, permite comparar directamente el efecto de los deltas frente al modelo cuantizado original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de fidelidad del trasplante: coseno de 0,9943 y 0,9944 de los expertos fusionados de 4 bits frente a los pesos previos a la ablacion, con un RMS de delta mediano de 0,279 (aproximadamente el 28% de los elementos se desplaza un paso de codigo); las familias de 8 bits alcanzan un coseno mayor o igual a 0,99992. Tambien se indica un tiempo de carga en frio de 15 s y un consumo residente de 23,74 GB con SSD N-gram Offload activado, medidos en un M5 Max de 128 GB.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 42,13 GB con la tabla n-gram en memoria (por defecto) y aproximadamente 23,74 GB con SSD N-gram Offload activado.
- GPU recomendadas: el runtime objetivo es oMLX sobre Apple Silicon (probado en M5 Max de 128 GB). Para GPUs NVIDIA no se documenta soporte en esta ficha, dado que los pesos estan en formato MLX.
- Cabe en GPU de consumo: en Apple Silicon, si la memoria unificada es de al menos 32 GB con offload del n-gram; en GPUs NVIDIA consumer no hay ruta de despliegue documentada.
- Opciones de despliegue: oMLX version 0.8.5 o superior, con el tipo qwen4_moe y Trust Remote Code activado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se reporta el tiempo de carga en frio de 15 s; no hay cifras de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| umixer/Qwen4-35B-SC117-Swiftfly2-oQ4e-mix6-mtp | 56,8B totales, ~3B activos | 984k | oQ4e-mix6 (4/6/8 bits) | Apache 2.0 | MLX, oMLX >= 0.8.5 |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 56,8B totales, ~3B activos | 984k | oQ4e (4 bits/g64) | Apache 2.0 | MLX |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 56,8B totales, ~3B activos | 984k | oQ6e (6 bits) | Apache 2.0 | MLX |
| Safasfly/Swiftfly-2.0-Qwen4-35B-A3B | 56,8B totales, ~3B activos | 984k | LoRA sobre base (no cuantizado) | No disponible | PEFT |

Las tres alternativas comparten el mismo modelo base y, por tanto, el mismo tamano y contexto; la diferencia esta en la cuantizacion y en los deltas aplicados. La ficha de umixer es la unica que combina ablacion y LoRA de brevedad en un pack cuantizado listo para oMLX. Los datos de rendimiento comparado no estan disponibles para ninguna de ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado del chat ejecutan codigo Python incluido en el repositorio, lo que implica un riesgo de seguridad si no se confia en el autor.
- La ablacion de la direccion de rechazo elimina las negativas del modelo; esto puede producir respuestas a solicitudes que el modelo base rechazaria, con implicaciones eticas y de seguridad en produccion.
- El LoRA Swiftfly 2.0 puede degradar la calidad en tareas que requieren respuestas largas o detalladas, al forzar brevedad.
- La absorcion de deltas por debajo de un paso de cuantizacion es esperada: algunos tensores del LoRA no tienen efecto fisico sobre los codigos.
- El modelo esta empaquetado solo para MLX; no hay ruta de despliegue documentada para CUDA, vLLM, llama.cpp u Ollama.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion inherente al modelo base; no se aportan evaluaciones de fidelidad factual mas alla de la sonda cualitativa del autor.
- Ficha con cero descargas y creada en diciembre de 2026: no hay validacion independiente de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el codigo de tokenizacion y chat incluido debe auditarse antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umixer/Qwen4-35B-SC117-Swiftfly2-oQ4e-mix6-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack base con ablacion SC117: https://huggingface.co/umixer/Qwen4-35B-SC117-abliterated-oq4e-mix6-mtp
- Fuente de la ablacion (GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- LoRA Swiftfly 2.0: https://huggingface.co/Safasfly/Swiftfly-2.0-Qwen4-35B-A3B
- Cuantizacion oQ4e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Cuantizacion oQ6e-mtp: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Cuantizador oQ y runtime oMLX: https://github.com/jundot/omlx
