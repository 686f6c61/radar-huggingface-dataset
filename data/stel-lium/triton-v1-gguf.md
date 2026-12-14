# STEL-LIUM/Triton-v1-GGUF

## Resumen

Triton v1 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 35.505 millones de parametros totales y aproximadamente 3.000 millones activos por token, desarrollado por Stellium como motor de su aplicacion de escritorio Triton. No es un modelo entrenado desde cero: se trata de una mezcla de pesos (weight merge) de cuatro modelos abiertos que comparten la arquitectura Qwen3.6 MoE, identificada en llama.cpp como `qwen35moe`. El resultado se distribuye en formato GGUF cuantizado a Q4_K_M, junto con un proyector de vision en bf16.

El modelo esta pensado para uso local en tareas de chat, generacion de codigo y agentes con tool calling, e incluye una funcionalidad temprana de construccion CAD integrada en la aplicacion de escritorio de Stellium. La mezcla se realizo en dos pasos: primero se combino Ornith-1.5-35B-A3B como parental principal con KAT-Coder-V2.5-Dev sobre la base Qwen3.6-35B-A3B, y despues se aplico una interpolacion con Empero Qwen3.8-35B-A3B-Distill. Los routers de expertos, embeddings, cabeza de salida, cabeza MTP (draft) y torre de vision se conservan del primer paso.

Es relevante ahora porque ofrece una via practica de ejecutar un MoE de 35B con vision en hardware de consumo (dos GPU de 16 GB), con licencia Apache 2.0 y compatibilidad con llama.cpp. El autor advierte explicitamente de que no supera a modelos frontera en matematicas o ciencia, y de que las capacidades multilingues, de escritura creativa y de contexto muy largo no han sido medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen3.6 MoE, `qwen35moe` en llama.cpp) |
| Parametros totales | 35.505.251.456 (~35,5B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 131.072 tokens (configuracion de prueba del autor) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | Ingles (unico declarado; calidad multilingue no medida) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas proyector de vision mmproj en bf16 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas MoE de la familia Qwen3.6, con unos 35,5B parametros totales y aproximadamente 3B activos por token. Todos los modelos parentales comparten esta arquitectura, lo que permite una mezcla peso a peso sin necesidad de reentrenamiento. La mezcla se construyo con un script propio del proyecto en dos etapas: una base "a0" que combina Ornith-1.5-35B-A3B (parental principal) con KAT-Coder-V2.5-Dev sobre Qwen3.6-35B-A3B, y despues Triton v1 = a0 + 0,5 x (Empero Qwen3.8-35B-A3B-Distill - Qwen3.6-35B-A3B). Los routers de expertos, embeddings, cabeza de salida, cabeza MTP (draft) para decodificacion especulativa y torre de vision se heredan de a0.

No se utilizaron datos de entrenamiento nuevos para la mezcla. El resultado se convirtio a GGUF y se cuantizo a Q4_K_M, e incluye la cabeza MTP (draft) que habilita decodificacion especulativa en llama.cpp. El modelo incorpora vision a traves de un proyector mmproj independiente en bf16 (0,9 GB). No se dispone de informacion sobre composicion del dataset original, numero de tokens de entrenamiento ni procesos de RLHF/DPO de los modelos parentales en la informacion proporcionada.

## Capacidades

- Generacion de texto y respuestas largas: en una prueba de generacion de 8,9k tokens completo las 40 secciones solicitadas sin entrar en bucle, a unos 103 tokens por segundo en el hardware del autor.
- Generacion de codigo: supero 5 de 5 tareas en un examen propio de codigo agentico (evaluador de expresiones, contador thread-safe, ordenacion topologica con ciclos, parser CSV) en cada una de 3 ejecuciones.
- Tool calling y agentes: en 4 tareas de reparacion multi-paso con bucle de herramientas real (inventario, libro mayor, paginador, kit de texto) las 4 terminaron con tests en verde; 2 de ellas agotaron el presupuesto de pasos.
- Construccion de grafos de workflow: a partir de una peticion en lenguaje natural funciono en 3 de 4 turnos de chat.
- Razonamiento matematico: puntuacion de 50,0 % en AIME 2026 (30 problemas, un intento).
- Vision: carga con el proyector mmproj y admite entrada image-text-to-text; sin benchmark de vision publicado para esta build exacta.
- CAD via aplicacion Triton: planificacion de producto, diseno de piezas, comprobacion de ajustes, analisis de tensiones y lista de materiales, usando las herramientas CAD nativas de la app de escritorio (no disponible solo con el GGUF).
- Decodificacion especulativa mediante cabeza MTP (draft) incluida en el GGUF.
- Capacidades multilingues: no declaradas ni medidas (solo ingles).

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en un editor o pipeline de CI/CD para generar, revisar y reparar codigo en ingles, con tool calling para ejecutar tests y consultar el repositorio. Su tamano (Q4_K_M, 21,7 GB) permite desplegarlo en dos GPU de 16 GB sin depender de la nube.
- Agentes de reparacion multi-paso: con un bucle de herramientas real (ficheros, shell, APIs internas) el modelo completo 4 de 4 tareas de reparacion en las pruebas del autor, lo que lo hace adecuado para automatizar correcciones acotadas con verificacion por tests.
- Chat de contexto largo: con 131.072 tokens de ventana configurados y KV cache en q4_0, sirve para conversaciones multi-turno o analisis de documentos extensos, aunque la calidad en contexto muy largo no ha sido medida y debe validarse.
- Automatizacion de flujos de trabajo: la construccion de grafos de workflow a partir de una peticion en lenguaje natural (3 de 4 exitos) permite prototipar orquestadores internos donde el modelo traduce intenciones a pasos ejecutables.
- Diseno asistido por ordenador (CAD): dentro de la aplicacion Triton, el modelo planifica productos, disena piezas parametricas y de catalogo, comprueba interferencias y genera listas de materiales. Los planes requieren revision humana por errores de ingenieria detectados en las pruebas del autor.
- Procesamiento de imagenes y documentos tecnicos: con el proyector de vision puede describir capturas, diagramas o planos y combinarlos con texto, por ejemplo para extraer especificaciones de una imagen y generar codigo o pasos de montaje.
- Prototipado de asistentes tecnicos en ingles: dado su licencia Apache 2.0 y su ejecucion local, es util para entornos con requisitos de privacidad donde no se puede enviar codigo o datos a APIs externas.

## Benchmarks y rendimiento

Los unicos datos publicados son las pruebas propias del autor, no benchmarks publicos estandarizados. Se presentan tal cual:

| Prueba | Resultado | Notas |
|---|---|---|
| AIME 2026 (30 problemas, 1 intento) | 50,0 % | El parental a0 obtuvo 53,3 % en el mismo arnes |
| Examen de codigo agentico (5 tareas) | 5/5 en 3 ejecuciones | En cada ejecucion una tarea agoto el limite de pasos |
| Reparacion multi-paso con herramientas (4 tareas) | 4/4 con tests en verde | 2 de 4 agotaron el presupuesto de pasos |
| Construccion de grafo de workflow | 3/4 turnos | 1 turno fallo |
| Generacion larga (8,9k tokens) | 40/40 secciones, sin bucle | ~103 tokens/s en hardware del autor |
| Vision | Sin puntuacion | No hay benchmark para esta build |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks publicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 21,7 GB para los pesos Q4_K_M + 0,9 GB para el proyector de vision + cache de contexto. Con 131.072 tokens de contexto y KV cache q4_0, el autor uso unos 32 GB de VRAM totales.
- GPU recomendadas: dos GPU de 16 GB (configuracion probada por el autor, reparto uniforme de capas). Una sola GPU de 24 GB (RTX 4090, A10G) puede ser insuficiente para contexto largo con estos pesos; una A100 40 GB o H100 permite holgura para contexto y lotes mayores.
- Cabe en consumer GPU: si, en configuraciones de dos GPU de 16 GB (por ejemplo, 2x RTX 4080/4090). En una sola GPU de 16 GB habria que reducir `-ngl` y `-c`, con parte de las capas en CPU; el autor no midio configuraciones menores.
- Opciones de despliegue: llama.cpp (requiere una build que soporte la arquitectura `qwen35moe` y vision `mmproj`; el autor uso su propio fork y no ha probado llama.cpp estandar con estos ficheros exactos). No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: aproximadamente 103 tokens/s en generacion larga en el setup de dos GPU de 16 GB. No hay datos de latencia de primer token ni de throughput con lotes.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con los modelos parentales de la mezcla, que comparten arquitectura y tamano:

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Triton v1 | ~35,5B | ~3B | 131.072 (config. probada) | Apache 2.0 | Mezcla con vision, MTP y CAD via app |
| Qwen3.6-35B-A3B | ~35B | ~3B | no disponible | no disponible | Base arquitectonica de la mezcla |
| Ornith-1.5-35B-A3B | ~35B | ~3B | no disponible | no disponible | Parental principal de a0 |
| Empero Qwen3.8-35B-A3B-Distill | ~35B | ~3B | no disponible | no disponible | Aporta el delta de la interpolacion final |
| KAT-Coder-V2.5-Dev | no disponible | no disponible | no disponible | no disponible | Mezclado en la base a0 para codigo |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- No supera a modelos frontera en matematicas ni en codigo cientifico; el propio autor lo indica (AIME 2026: 50,0 % frente a 53,3 % del parental a0).
- Calidad multilingue no medida: solo se declara ingles, por lo que el uso en castellano u otros idiomas no esta validado.
- Calidad de escritura creativa y de contexto muy largo no medida; no debe asumirse un rendimiento fiable en ventanas cercanas a 131k tokens.
- Riesgo de alucinacion y de errores de ingenieria en los planes CAD: el autor advierte de que sus planes de producto contienen errores y requieren revision humana; pasar la comprobacion del motor CAD no certifica que un diseno funcione o sea imprimible.
- En las pruebas de codigo y agentes, varias tareas agotaron el limite de pasos en lugar de terminar limpiamente: el modelo tiende a ser lento o poco eficiente en bucles de herramientas.
- Requiere una build de llama.cpp que soporte `qwen35moe` y `mmproj`; llama.cpp estandar no ha sido probado por el autor con estos ficheros exactos.
- El repositorio corresponde a Triton v1; el autor indica que Triton V1.1 (base Qwen4-35B-A3B, 3 bits) es el modelo por defecto actual y se distribuye en otro repositorio.
- Licencia Apache 2.0 permite uso comercial, pero al ser una mezcla de pesos conviene revisar las licencias de los modelos parentales para confirmar compatibilidad en produccion.
- La funcionalidad CAD depende de la aplicacion de escritorio Triton y no esta disponible solo con el GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/STEL-LIUM/Triton-v1-GGUF
- Triton V1.1 (modelo por defecto actual): https://huggingface.co/STEL-LIUM/Triton-V1.1-GGUF
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Modelo base Empero Qwen3.8-35B-A3B-Distill: https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill
- Modelo base Ornith-1.5-35B-A3B: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Modelo base KAT-Coder-V2.5-Dev: https://huggingface.co/Kwaipilot/KAT-Coder-V2.5-Dev

No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
