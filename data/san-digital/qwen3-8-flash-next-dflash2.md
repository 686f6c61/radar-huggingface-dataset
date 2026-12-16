# san-digital/Qwen3.8-Flash-Next-DFlash2

## Resumen

DFlash2 para Qwen3.8 Flash-Next es un modelo borrador (drafter) de decodificacion especulativa publicado por san-digital, pensado para acelerar la inferencia del modelo Qwen3.8 Flash-Next de 177.000 millones de parametros. No es un modelo generativo autonomo: es un componente auxiliar de 603 millones de parametros que propone tokens candidatos que el verificador grande valida en paralelo, reduciendo el numero de pasos secuenciales necesarios para completar una respuesta.

El checkpoint se distribuye en `safetensors` (81 tensores en BF16, 1,21 GB en disco y unos 788 MB cuantizado al cargar) y esta afinado sobre el drafter previo de incoai en dos etapas: primero con 2.013 conversaciones (aproximadamente 1,75 millones de tokens generados de japones, razonamiento y codigo) y despues durante 500 pasos sobre 248 conversaciones usando estados ocultos del verificador Q4_K de tokspur. El resultado declarado es un aumento de las propuestas aceptadas por ronda de 2,45 a 2,73 en 32 prompts de codigo reservados.

Su relevancia es practica: permite ejecutar un modelo de 177B en un MacBook Pro con 128 GB de memoria unificada (M5 Max de 40 nucleos) a velocidades declaradas de 232-255 tokens/s en tareas de codigo, con hasta 15 propuestas por ronda y verificacion de hasta 7 tokens borrador simultaneamente en GPU con el preset de velocidad de tokspur 0.12.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa (bloques de 16 tokens) sobre Qwen3.8 Flash-Next |
| Parametros totales | 603.065.600 (0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el drafter; el modelo verificado soporta hasta 1.048.576 tokens (1M) |
| Tipos de cuantizacion | BF16 en origen; ~788 MB cuantizado al cargar; verificador asociado en Q4_K |
| Idiomas soportados | no disponibles en metadatos; la model card menciona japones y multilingue, con vocabulario de borrador CJK de 64K |
| Licencia | qwen-community-license-1.0-and-apache-2.0 (componentes Qwen bajo Qwen Community License 1.0; componentes incoai bajo Apache 2.0) |
| Formato de pesos | safetensors (81 tensores BF16, 1,21 GB) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa con tamano de bloque de 16 tokens, configurado en `config.json`. Durante la inferencia propone hasta 15 tokens por ronda; el verificador Flash-Next comprueba hasta 7 tokens borrador a la vez en GPU con el preset de velocidad. En decodificacion greedy se aceptan los tokens que coinciden exactamente con la eleccion del verificador, y con muestreo se aplica rejection sampling exacto, de modo que la distribucion de salida no se altera respecto a la del modelo grande.

El entrenamiento parte del drafter de incoai (`incoai/Qwen3.8-Flash-Next-DFlash2`, revision `a22a1744`) y se divide en dos fases: una primera sobre 2.013 conversaciones con unos 1,75 millones de tokens generados que cubren japones, razonamiento y codigo, y una segunda de 500 pasos sobre 248 conversaciones que utiliza los estados ocultos del verificador cuantizado Q4_K de tokspur. Con el checkpoint final y el calendario de horizonte, las propuestas aceptadas por ronda pasan de 2,45 a 2,73 en una evaluacion de 32 prompts de codigo reservados. El modelo base verificado es `Qwen/Qwen3.8-Flash-Next` (revision `34567a47`), de 177.000 millones de parametros.

## Capacidades

- Aceleracion de decodificacion especulativa para Qwen3.8 Flash-Next: hasta 15 propuestas por ronda y verificacion de hasta 7 tokens borrador simultaneamente.
- Compatibilidad con decodificacion greedy (aceptacion exacta) y con muestreo (rejection sampling exacto).
- Vocabulario de borrador CJK de 64K (`--dflash2-vocab-gather cjk64k`) para cargas en chino, japones y coreano, con modo de busqueda hibrido (`--dflash2-lookup hybrid`).
- Soporte de cache de prefijo compartida (`--shared-prefix-cache`) para reutilizar prompts entre peticiones.
- Integracion con tokspur 0.12.0 o superior en macOS 26+ sobre Apple Silicon (Metal 4 NAX en M5 requiere macOS 27+).
- No es un modelo de proposito general: no genera texto de forma autonoma, no hace tool calling ni razonamiento por si mismo; esas capacidades pertenecen al verificador Flash-Next.

## Casos de uso

- Servicio de completado de codigo en local: el drafter acelera las respuestas de un modelo de 177B en un Mac con 128 GB de memoria unificada; en la evaluacion del autor se alcanzaron 232,4 tokens/s en 4 completados HTTP en Rust y 254,7 tokens/s con peticiones cacheadas de 256 tokens.
- Agentes de programacion concurrentes: con 8 agentes compartiendo una ventana de 1.048.576 tokens, el autor reporta 59,6 tokens/s agregados con 16/16 respuestas verificadas, un escenario adecuado para pipelines multiagente sobre un unico equipo.
- Redaccion y revision de documentos en japones: la model card cita las herramientas `tokspur mcp` y `tokspur review --export-docx` para marcas de revision en Word, con el vocabulario CJK de 64K activado para mejorar la aceptacion de propuestas.
- Flujos con prompts largos y repetidos: la cache de prefijo compartida permite reutilizar los 2.048 tokens de prompt en todas las peticiones HTTP, util en asistentes con system prompt extenso o RAG con contexto fijo.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el checkpoint sirve como referencia reproducible para medir tokens aceptados por ronda (2,73 frente a 2,45 del drafter previo) en tareas de codigo.
- Despliegue de bajo coste en estaciones de trabajo Apple Silicon: evita depender de GPUs dedicadas para servir un modelo de 177B cuantizado en Q4_K con latencias de alrededor de 1 segundo por respuesta corta.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (MacBook Pro de 128 GB con M5 Max de 40 nucleos, tokspur 0.11.0):

| Escenario | Resultado |
|---|---|
| 4 completados HTTP en Rust, vocabulario de borrador de 32K | 232,4 tokens/s |
| 4 completados HTTP en Rust, vocabulario de borrador de 8K | 233,4 tokens/s |
| Peticiones cacheadas de 256 tokens en Rust | 254,7 tokens/s (1,01 s por respuesta completa) |
| 8 agentes de codigo concurrentes, ventana de 1M | 59,6 tokens/s agregados, 16/16 respuestas verificadas |
| Propuestas aceptadas por ronda (32 prompts de codigo reservados) | 2,73 (frente a 2,45 del drafter previo) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima declarada: 128 GB en Apple Silicon (MacBook Pro con M5 Max de 40 nucleos en las pruebas).
- Sistema operativo: macOS 26 o superior; Metal 4 NAX en M5 requiere macOS 27 o superior.
- VRAM del drafter: 1,21 GB en BF16 y unos 788 MB cuantizado al cargar; el grueso del consumo corresponde al verificador de 177B en Q4_K.
- No cabe en GPU de consumo convencional con el verificador completo; el drafter por si solo si es ligero, pero carece de utilidad sin el modelo grande.
- Despliegue: tokspur 0.12.0 o superior (`tokspur --model flash-next pull --dflash2` y `serve --speed-preset --drafter dflash2 --shared-prefix-cache`).
- Latencia y throughput: ver tabla de benchmarks; 1,01 s para respuestas cacheadas de 256 tokens y 59,6 tokens/s agregados con 8 agentes concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2 para Qwen3.8 Flash-Next (este) | 0,6B (drafter) | no disponible (verificador hasta 1M) | 232,4-254,7 tokens/s en M5 Max; 2,73 propuestas aceptadas/ronda | Qwen Community License 1.0 + Apache 2.0 | Hugging Face, tokspur 0.12.0 |
| Drafter previo de incoai (`incoai/Qwen3.8-Flash-Next-DFlash2`) | no disponible | no disponible | 2,45 propuestas aceptadas/ronda | Apache 2.0 | Hugging Face |
| Qwen3.8 Flash-Next (verificador) | 177B | 1.048.576 tokens | no disponible sin drafter | Qwen Community License 1.0 | Hugging Face, GGUF Q4_K de tokspur |

No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el verificador Qwen3.8 Flash-Next y el runtime tokspur 0.12.0 o superior; no funciona con llama.cpp, vLLM, Ollama ni TGI segun la informacion disponible.
- Dependencia de plataforma: solo Apple Silicon con macOS 26+ y al menos 128 GB de memoria unificada; no hay soporte documentado para CUDA.
- El rendimiento reportado proviene del propio autor y de una configuracion concreta (M5 Max de 40 nucleos, tokspur 0.11.0 en las cifras); no hay evaluacion independiente.
- La ganancia de aceptacion (2,73 frente a 2,45) se midio en 32 prompts de codigo reservados; no hay datos para otros dominios ni para lenguas distintas del japones y el ingles.
- Licencia mixta: los componentes derivados de Qwen se rigen por la Qwen Community License 1.0, cuyas secciones 1 y 2 condicionan el uso comercial; es necesario revisarlas antes de desplegar en produccion.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un drafter, la calidad final del texto depende del verificador.
- El vocabulario CJK de 64K y el modo de busqueda hibrido son opcionales y deben activarse explicitamente para cargas en chino, japones o coreano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Modelo base Qwen3.8 Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/34567a4712bc9766c4449e2e98e4468bfa24d915
- Drafter previo de incoai: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2/tree/a22a1744e85c17364dcc54a6a420af7135d4c7f6
- Verificador en GGUF Q4_K: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Coleccion Flash-Next: https://huggingface.co/collections/san-digital/tokspur-qwen38-flash-next-6b1d7dbea2ab3355fd489f56
- tokspur: https://tokspur.com/
- Documentacion de configuracion (drafter y contexto de 1M): https://tokspur.com/docs/configuration/
- Resultados de benchmarks: https://tokspur.com/results/#flash-next-rust
- Repositorio en GitHub: https://github.com/san-digital/tokspur
- Licencia Qwen: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/LICENSE
- Licencia Apache: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/LICENSE-APACHE
- Creditos: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/NOTICE
