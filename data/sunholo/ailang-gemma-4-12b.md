# Sunholo/ailang-gemma-4-12b

## Resumen

AILANG 12B es un ajuste fino de `google/gemma-4-12b-it` desarrollado por Sunholo, especializado en la generacion de codigo en AILANG, un lenguaje funcional puro con tipos de efecto (row-polymorphic effect types) y verificacion formal de contratos mediante Z3 SMT. El modelo resuelve un problema concreto: los modelos de 12B sin entrenar solo escriben AILANG valido si se les inyecta un prompt de ensenanza de 27.000 tokens en cada peticion, lo que consume aproximadamente 78 GB de memoria KV-cache y entre 5.000 y 8.800 tokens de razonamiento por turno. AILANG 12B comprime ese prompt 13 veces, hasta unos 2.000 tokens, mediante el prompt compacto `ft-compact-v1`.

El modelo parte de la arquitectura multimodal de Gemma 4 (pipeline `image-text-to-text`), conserva las torres de vision y multimodal del modelo base y anade un adaptador LoRA de rango 32 de aproximadamente 500 MB. Dispone de 11.907.350.272 parametros totales en precision completa BF16, con pesos en safetensors fusionados. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

Su relevancia actual radica en su orientacion como sustrato de ejecucion determinista para agentes de IA: el modelo ha sido entrenado para autodescubrir la API del lenguaje en tiempo de ejecucion (`ailang docs <modulo>`), leer diagnosticos del compilador y verificar su propia salida con `ailang check`, `ailang test` y `ailang run`, en lugar de alucinar funciones de libreria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Gemma 4 12B (pipeline image-text-to-text), con torres de vision y multimodal preservadas; ajuste fino mediante LoRA de rango 32 |
| Parametros totales | 11.907.350.272 (11,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens por defecto en la configuracion Ollama (`num_ctx 16384`); el contexto maximo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | BF16 (pesos fusionados de precision completa); mxfp8 en Ollama (`-q mxfp8`); MLX 4-bit (`Sunholo/ailang-gemma-4-12b-mlx-4bit`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 fusionado), adaptador LoRA en `lora/`, `Modelfile` de Ollama, variante MLX 4-bit |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 12B, un transformer multimodal que procesa texto e imagenes (pipeline `image-text-to-text`). El ajuste fino se aplica como un adaptador LoRA de rango 32 sobre los pesos del modelo base, y el repositorio distribuye tanto los safetensors BF16 fusionados (con las torres de vision y multimodal intactas) como el adaptador LoRA independiente de unos 500 MB. El entrenamiento se centro en tres ejes: fluidez verificada en AILANG (modulos de repositorio verificados por compilador y por `ailang run`, directorio `examples/`, tarjetas de libreria estandar y episodios de contratos Z3 `requires`/`ensures` con tablas de tests en linea), habitos de autodescubrimiento en tiempo de ejecucion (llamadas a `ailang docs`, lectura de diagnosticos del compilador y verificacion con `ailang check`/`test`/`run`) y coherencia de modo con razonamiento mediante etiquetas think, junto con destilacion de contexto de la misma familia Gemma 4 y recuperacion on-policy de escritura de fichero completo.

Entre las innovaciones destacables figuran la compresion del prompt de ensenanza de 27.000 a 2.000 tokens (`ft-compact-v1`), la inmunidad a bucles de herramientas (se reporta 0 espirales de muerte en operaciones `edit` y 0,00% de respuestas descartadas de 500 tokens o mas) y la integracion nativa de verificacion formal mediante Z3 SMT. El modelo esta alineado con AILANG v1.0.0.

## Capacidades

- Generacion de codigo en AILANG, lenguaje funcional puro con tipos de efecto (`! {IO, FS, Net}`) y polimorfismo de filas.
- Verificacion formal de contratos con Z3 SMT (`requires`/`ensures` mediante `ailang ai-check`) y tablas de tests en linea.
- Razonamiento con modo de pensamiento coherente mediante etiquetas think.
- Autodescubrimiento de API en tiempo de ejecucion: consulta `ailang docs <modulo>` en lugar de inventar funciones.
- Lectura e interpretacion de diagnosticos del compilador y reparacion iterativa.
- Uso de herramientas (tool calling) en bucles de agente, con recuperacion de escritura de fichero completo.
- Capacidades multimodales de entrada imagen-texto heredadas de Gemma 4 12B (torres de vision preservadas).
- Soporte de agentes multi-paso y enjambres paralelos (probado con 4 workers en Apple Silicon).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Generacion de modulos AILANG verificados: el modelo escribe funciones como `mergeSort(xs: [int]) -> [int]` y las valida con `ailang check`, `ailang test` y `ailang run`, lo que permite integrar la generacion de codigo en pipelines con garantia de compilacion y ejecucion correcta.
- Agentes de codificacion autonomos: gracias a sus habitos de autodescubrimiento (`ailang docs`) y a la recuperacion on-policy sin espirales de edicion, puede operar en bucles de agente multi-paso sobre repositorios completos sin intervencion humana constante.
- Enjambres de agentes en hardware de consumo: con `OLLAMA_NUM_PARALLEL=4` y `OLLAMA_CONTEXT_LENGTH=16384` alcanza aproximadamente 2,77x de throughput agregado en unos 45 GB de memoria unificada en Apple Silicon, adecuado para orquestacion local de varios agentes.
- Verificacion formal de contratos en produccion: el modelo genera contratos `requires`/`ensures` verificables con Z3, util para validar invariantes en sistemas criticos antes de desplegar codigo.
- Sustrato de ejecucion determinista para agentes: al comprimir el prompt de ensenanza a 2.000 tokens, reduce el coste por turno de aproximadamente 180.000 a 18.000-25.000 tokens, lo que abarata drasticamente el despliegue local de agentes que escriben codigo.
- Asistente de desarrollo integrado en CI/CD: puede invocarse via API compatible con OpenAI (`/v1/chat/completions`) o mediante el CLI `ailang`, pasando el prompt compacto como mensaje de sistema, para generar y validar parches de codigo AILANG en pipelines automatizados.
- Prototipado rapido en Ollama: la imagen publicada incluye `num_ctx 16384`, `temperature 1`, `top_k 64`, `top_p 0.95` y el prompt `ft-compact-v1` precargado, lo que permite escribir AILANG valido desde el primer comando sin configuracion adicional.

## Benchmarks y rendimiento

Los benchmarks reportados por el autor estan verificados por compilador, runtime y stdout exacto, con 24 benchmarks estrictamente reservados (sin soluciones, casi-duplicados ni episodios sinteticos en entrenamiento).

Suite de agente reservada (24 ejecuciones, `pi --tool-policy lean`):

| Modelo y prompt | Tamano de prompt | Tasa de exito | Mediana de tiempo (todas) | Mediana de tiempo (exitos) | Tokens medios por ejecucion | ELO de agente |
|---|---|---|---|---|---|---|
| Gemma 4 12B sin entrenar + compacto (control) | 2k tok | 58,3% (1 ensayo) | – | – | – | 1.607 |
| AILANG 12B v1.0.0 + compacto | 2k tok | 62,5% (15/24); 83,3% (10/12) tareas entre brazos | 55,8 s (3,26x mas rapido) | 36,7 s (4,33x mas rapido) | ~18k-25k (~10x menor) | 1.686 |
| Gemma 4 12B sin entrenar + prompt de ensenanza completo | 27k tok | 75,0% (18/24) | 181,8 s (1,00x) | 159,0 s (1,00x) | ~180k+ | 1.861 |

ELO en modo estandar (150 ensayos, autorreparacion activada):

| Modelo | Prompt | Coste | Tasa de exito (50) | ELO conjunto fase 0 | ELO solo 23 reservados |
|---|---|---|---|---|---|
| Qwen3.8 27B (denso abierto) | Completo 27k | local | 94% | 2.252 (2.370 solo) | 2.236 |
| GLM-5.3 Flash (nube) | Completo 27k | medido | 79% | 1.857 | – |
| Qwen4 35B-A3B (MoE abierto) | Completo 27k | local/OR | 81% | 1.851 | 1.801 |
| Gemini 3.5 Flash-Lite (nube) | Completo 27k | medido | 64% | 1.594 | – |
| Gemma 4 31B (denso abierto) | Completo 27k | local/OR | 58% | 1.604 (1.618 solo) | 1.541 |
| AILANG 12B v1.0.0 | Compacto 2k | 0 $ local | 48,7% (53,3% excl. timeout) | 1.529 (1.498 solo) | 1.391 (47,2% core, sin `ailang docs`) |
| Gemma 4 12B sin entrenar (base) | Completo 27k | 0 $ local | 48,0% (54,0% excl. timeout) | 1.517 (1.535 solo) | 1.564 (19/23 sin timeout) |
| Gemma 4 26B-A4B (MoE abierto) | Completo 27k | local/OR | 46% | 1.503 (1.518 solo) | 1.478 |
| DeepSeek V4 Flash (nube) | Completo 27k | medido | 45% | 1.439 | – |
| Ministral 3 14B | Completo 27k | local/OR | 33% | 1.363 (1.375 solo) | 1.299 |
| Gemma 4 12B sin entrenar (base) | Compacto 2k | 0 $ local | 13,9% (10/72) | ~1.217 | 1.217 (13,9% core) |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 11,9B parametros ocupan aproximadamente 24 GB (el repositorio completo pesa 24,5 GB). En mxfp8 se reduce a unos 12-13 GB; en MLX 4-bit, a unos 6-7 GB.
- GPU recomendadas: A100 o H100 para BF16 con contexto completo; RTX 4090 (24 GB) para BF16 justo al limite o mxfp8 con holgura.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 o mxfp8, y en GPUs de 8-12 GB con cuantizacion 4-bit (MLX).
- Despliegue: Ollama (`ollama run marked/ailang-gemma-4-12b`), MLX (`mlx-lm`) en Apple Silicon, transformers con safetensors, y API compatible con OpenAI (`/v1/chat/completions`). No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: mediana de 55,8 s por ejecucion completa en la suite de agente (36,7 s en ejecuciones exitosas); throughput agregado de aproximadamente 2,77x con 4 workers paralelos en unos 45 GB de memoria unificada en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de exito (suite agente) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AILANG 12B v1.0.0 | 11,9B | 16k (Ollama) | 62,5% (2k prompt) | Apache 2.0 | Hugging Face, Ollama Hub, MLX |
| Gemma 4 12B sin entrenar | 12B | no disponible | 58,3% (2k) / 75,0% (27k) | Gemma (terminos de Google) | Hugging Face |
| Gemma 4 26B-A4B (MoE) | 26B (4B activos) | no disponible | 46% (27k) | Gemma (terminos de Google) | Hugging Face |
| Ministral 3 14B | 14B | no disponible | 33% (27k) | no disponible | Hugging Face |

La ventaja diferencial de AILANG 12B no es la tasa de exito bruta frente al modelo base con prompt completo (62,5% frente a 75,0%), sino la eficiencia: alcanza el 62,5% con un prompt de 2k tokens y 55,8 s de mediana, frente a los 27k tokens y 181,8 s del base con prompt completo, lo que supone 3,26x menos tiempo y aproximadamente 10x menos tokens por ejecucion.

## Limitaciones y advertencias

- El unico idioma declarado es el ingles; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Especializado exclusivamente en AILANG: fuera de ese lenguaje su utilidad es limitada y no compite con modelos de proposito general.
- Riesgo de alucinacion de funciones de libreria mitigado pero no eliminado; el modelo esta entrenado para consultar `ailang docs`, pero puede omitir esa verificacion en algunos turnos.
- La tasa de exito en la suite de agente reservada (62,5%) implica que aproximadamente 1 de cada 3 tareas falla; requiere verificacion externa con `ailang check`/`test`/`run` en produccion.
- El contexto por defecto en Ollama es de 16.384 tokens; prompts o repositorios mas largos requieren ajuste manual de `num_ctx`.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 esta sujeto a los terminos de Google LLC, que pueden imponer condiciones adicionales.
- El modelo se publico el 9 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.
- Las cifras de benchmarks proceden exclusivamente del autor del modelo; no se han verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Sunholo/ailang-gemma-4-12b
- Sitio de AILANG: https://ailang.sunholo.com
- Repositorio AILANG en GitHub: https://github.com/sunholo-data/ailang
- Ollama Hub: https://ollama.com/marked/ailang-gemma-4-12b
- Variante MLX 4-bit: https://huggingface.co/Sunholo/ailang-gemma-4-12b-mlx-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
