# tmickleydoyle/ghost-typer-web

## Resumen

ghost-typer-web es la compilación para navegador de ghost-typer, un autocompletado de texto tipo "ghost text" orientado a prompts de programación. No es un transformer entrenado con descenso de gradiente, sino un modelo n-gram (Kneser-Ney modificado de orden 5, interpolado) compilado de forma cerrada a partir de un texto de entrenamiento y empaquetado en un formato binario propio (GHST v2) que un runtime TypeScript de cero dependencias interpreta en el cliente. Lo desarrolla tmickleydoyle y se publica con licencia MIT.

Su relevancia está en el despliegue: el artefacto principal, `model.bin`, ocupa 10,7 MB en cuantización uint8 y se carga en Chrome en unos 360 ms, con una latencia por pulsación de teclado de 2,5 ms de mediana y 4,3 ms en p95. No requiere GPU ni servidor: toda la inferencia ocurre en el dispositivo del usuario, lo que elimina costes de API y problemas de privacidad en el autocompletado.

El modelo cubre 30.893 palabras y 512.533 contextos, y está pensado exclusivamente para inglés. Se relaciona con el modelo denso de la familia (un `LlamaForCausalLM` de 400 M de parámetros, con un 97 % de ceros, en el repo principal), pero no es una cuantización de sus pesos: es una compilación hermana con ajustes específicos de navegador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | n-gram interpolado con suavizado Kneser-Ney modificado de orden 5; un neurón MLP por contexto en el modelo denso equivalente |
| Parámetros totales | no disponible (el modelo denso de la familia declara 400 M de parámetros, 97 % ceros) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | contexto de 5 tokens (n-gram de orden 5); no hay ventana de atención |
| Tipos de cuantización | uint8 (`model.bin`, 10,7 MB) y float32 (`model-f32.bin`, 16,8 MB) |
| Idiomas soportados | inglés |
| Licencia | MIT |
| Formato de pesos | binario propietario GHST v2 (`model.bin`, `model-f32.bin`); no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un n-gram de orden 5 con suavizado Kneser-Ney modificado e interpolación, compilado mediante reglas de forma cerrada en lugar de entrenado. En el modelo denso de la familia, cada contexto se materializa como un neurón MLP que escribe cambios de logit sobre la distribución base de unigramas; la versión web almacena solo las partes no nulas: los tokens de contexto de cada neurón y los cambios de logit que produce. El compilador, los tests y los benchmarks están en el repositorio de GitHub del autor.

El texto de entrenamiento son prompts escritos por humanos procedentes de WildChat-1M (ODC-BY), OpenAssistant oasst2 (Apache-2.0), MBPP (CC-BY-4.0) y CoNaLa (MIT), más unas 1.100 frases cotidianas escritas por un asistente de programación con IA (Claude). La atribución de fuentes está en `data/SOURCES.md`. La versión v6 incorpora suavizado Kneser-Ney modificado y una regla de extensión por palabra (`policy.ext`) que solo lee el runtime actual; un runtime antiguo ignora `ext` y sus sugerencias caen por debajo del 90 % de precisión. La cuantización uint8 usa una escala por longitud de contexto y cuesta 0,14 puntos de ahorro de pulsaciones (23,00 % frente a 23,14 %) sin degradar la precisión (90,79 % frente a 90,73 %), medido sobre 1.711 prompts retenidos tecleados carácter a carácter. El runtime reproduce la distribución del siguiente token de PyTorch con un error inferior a 1e-3 nats cuando se le dan las tablas del modelo denso.

## Capacidades

- Autocompletado de texto en línea (ghost text) para campos de entrada, con sugerencia de la palabra en curso y extensión palabra a palabra.
- Umbral de confianza configurable: por defecto muestra la palabra si su probabilidad es ≥ 0,62 y la extiende mientras cada siguiente palabra sea ≥ 0,80; con `tau: 0.9` la precisión sube al 96,7 % y el ahorro de pulsaciones baja al 15,1 %.
- Inferencia completamente en el cliente, sin llamadas de red tras cargar el modelo.
- Runtime TypeScript de cero dependencias (`ghost-typer.js`, ESM empaquetado, unos 5 KB) con fuentes en `src/`.
- Lectura de ambos ficheros de pesos (uint8 y float32) con la misma API.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe nula: solo inglés.

## Casos de uso

- Autocompletado en editores de código y cuadernos web: el modelo sugiere continuaciones de prompts de programación en inglés con 2,5 ms de mediana por pulsación, suficiente para actualizar el ghost text sin bloquear el hilo de interfaz.
- Formularios y cajas de búsqueda en aplicaciones web: integrado mediante `CompiledAutocomplete.load()` sobre `model.bin`, ofrece sugerencias con umbral de confianza ajustable para no mostrar texto poco fiable.
- Herramientas internas con requisitos de privacidad: al ejecutarse íntegramente en el dispositivo, el texto tecleado no sale del navegador, lo que encaja en entornos con datos sensibles.
- Documentación y asistentes de escritura en inglés: las 1.100 frases cotidianas del corpus permiten extender frases comunes además de prompts técnicos.
- Aplicaciones sin backend de IA: el binario de 10,7 MB y el runtime de 5 KB se sirven como estáticos, sin GPU ni infraestructura de inferencia.
- Pruebas de concepto y demos de autocompletado: el repositorio incluye `index.html` y `demo.js` que cargan `./model.bin`, y el demo público está en GitHub Pages.
- Verificación de exactitud frente al modelo denso: `model-f32.bin` sirve como referencia sin cuantizar para comprobar que el runtime reproduce la distribución de PyTorch.

## Benchmarks y rendimiento

| Métrica | `model.bin` (uint8) | `model-f32.bin` (float32) |
|---|---|---|
| Precisión en prompts retenidos | 90,8 % | 90,7 % |
| Pulsaciones ahorradas | 23,0 % | 23,1 % |
| Tamaño | 10,7 MB | 16,8 MB |

Medición sobre 1.711 prompts retenidos tecleados carácter a carácter. La versión anterior (v5) obtenía 90,2 % de precisión y 22,2 % de pulsaciones ahorradas con el mismo tamaño. Con umbral `tau: 0.9` la precisión es del 96,7 % y el ahorro del 15,1 %. No se han publicado comparaciones con MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Sin GPU: la inferencia es CPU pura dentro del navegador.
- VRAM estimada: 0 GB; el modelo reside en memoria del proceso del navegador (10,7 MB en uint8, 16,8 MB en float32).
- Carga del fichero uint8: unos 360 ms en Chrome.
- Latencia por pulsación: 2,5 ms de mediana y 4,3 ms en p95 (medido con Bun).
- Despliegue: cualquier navegador moderno con soporte de módulos ESM; también sirve como ficheros estáticos con `python3 -m http.server`.
- No aplican vLLM, llama.cpp, Ollama ni TGI: el formato GHST v2 solo lo lee el runtime `ghost-typer.js`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Ejecución | Licencia |
|---|---|---|---|---|---|
| ghost-typer-web | n-gram KN-5 compilado | 10,7 MB (uint8) | 5 tokens | Navegador, CPU | MIT |
| ghost-typer (repo principal) | `LlamaForCausalLM` denso compilado | 400 M parámetros (97 % ceros) | no disponible | Servidor, PyTorch | MIT |
| Modelos de autocompletado neuronales tipo FIM | Transformer entrenado | cientos de millones a miles de millones | miles de tokens | GPU o CPU | variable |

La comparación con modelos neuronales de autocompletado no está respaldada por benchmarks publicados en la información disponible; las diferencias de arquitectura y de coste de despliegue son las únicas verificables.

## Limitaciones y advertencias

- Solo inglés: no hay soporte de otros idiomas.
- Contexto de 5 tokens: no mantiene coherencia más allá de la frase inmediata ni razona sobre el documento completo.
- No es un modelo generativo general: no responde instrucciones, no hace tool calling ni razonamiento multi-paso.
- Riesgo de sugerencias incorrectas fuera de los patrones vistos: la precisión del 90,8 % es sobre prompts retenidos del mismo dominio; en otros dominios puede degradarse.
- Dependencia estricta de versión: un runtime anterior a v6 ignora `policy.ext` y sus sugerencias caen por debajo del 90 % de precisión; hay que actualizar runtime y modelo juntos.
- El corpus de entrenamiento incluye texto generado por IA (unas 1.100 frases de Claude), lo que puede introducir sesgos de estilo.
- La licencia MIT permite uso comercial, pero la atribución de los datasets de origen debe conservarse según sus propias licencias (ODC-BY, Apache-2.0, CC-BY-4.0, MIT).
- Repositorio sin descargas ni likes en el momento de la consulta: ecosistema de usuarios y soporte muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tmickleydoyle/ghost-typer-web
- Modelo base: https://huggingface.co/tmickleydoyle/ghost-typer
- Demo: https://tmickleydoyle.github.io/ghost-typer/
- Repositorio del compilador, tests y benchmarks: https://github.com/tmickleydoyle/ghost-typer
- Dataset WildChat-1M: https://huggingface.co/datasets/allenai/WildChat-1M
- Dataset OpenAssistant oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset CoNaLa: https://huggingface.co/datasets/neulab/conala
