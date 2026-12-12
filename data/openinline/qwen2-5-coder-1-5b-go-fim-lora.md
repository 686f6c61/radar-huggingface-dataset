# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA

## Resumen

OpenInline Go FIM 1.5B LoRA es un adaptador LoRA de tipo fill-in-the-middle (FIM) para completado de codigo en Go, construido sobre el modelo base Qwen2.5-Coder-1.5B. Lo desarrolla OpenInline, un proyecto experimental que publica adaptadores especializados para mantener un unico modelo base sin modificar en memoria y alternar especialidades mediante adaptadores ligeros. El adaptador pesa 7,5 MB en `adapter_model.safetensors` y se distribuye bajo licencia Apache 2.0.

El modelo resuelve un problema concreto: anadir capacidad de autocompletado de expresiones Go (rellenar huecos entre un prefijo y un sufijo mediante los tokens FIM de Qwen) a un modelo base de codigo generalista de 1.500 millones de parametros, sin necesidad de duplicar los pesos del modelo base. La version publicada es la v0.1.0, marcada explicitamente como experimental por el autor.

Es relevante para quien quiera desplegar autocompletado local en editores Go con un consumo de memoria minimo: el adaptador se acopla dinamicamente al base Qwen2.5-Coder-1.5B cuantizado (Q8, MLX, GGUF) y anade la especialidad sin reentrenar ni fusionar pesos. El autor publica variantes BF16, MLX 8-bit, MLX 4-bit y GGUF del adaptador fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con adaptador LoRA sobre proyecciones Q, K, V y output de las capas 16-27 |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-Coder-1.5B); adaptador LoRA de 7,5 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-Coder-1.5B) |
| Tipos de cuantizacion | LoRA (adaptador), BF16 fusionado, MLX 8-bit, MLX 4-bit, GGUF (Q8_0 y Q4_K_M medidos) |
| Idiomas soportados | no disponible (especializado en codigo Go; el base soporta multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), BF16, MLX, GGUF |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-Coder-1.5B Base congelado en BF16. OpenInline entrena factores LoRA en FP32 sobre las proyecciones Q, K, V y output de las capas 16 a 27, con rango 16, alpha 32 y una sola pasada. El paso 320 se selecciono por la menor perdida en 453 ejemplos de validacion. La configuracion PEFT identifica la revision original del base y el adaptador no incluye los pesos del modelo base.

Los datos de entrenamiento provienen del dataset Go Fix SFT: 20.000 huecos (gaps) extraidos de 16.024 ficheros en 1.213 proyectos. Se excluyeron 73 ficheros marcados y sus grupos duplicados, se reemplazaron 100 ejemplos y se entreno desde el base original. La innovacion tecnica es el uso de los tokens fill-in-the-middle de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`) con decodificacion greedy y sin plantilla de chat, lo que permite insertar el completado respetando el espacio en blanco circundante.

## Capacidades

- Completado de codigo Go en modo fill-in-the-middle: rellena una expresion o sentencia entre un prefijo y un sufijo dados.
- Especializacion ligera sobre Qwen2.5-Coder-1.5B: hereda las capacidades generales de generacion de codigo del base y anade la especialidad Go.
- Intercambio de especialidades sin recargar el base: un unico modelo base en memoria con distintos adaptadores LoRA.
- Ejecucion local en CPU tras la primera descarga, segun el ejemplo de la model card.
- Compatibilidad con runtimes LoRA PEFT (Transformers + PEFT), MLX y llama.cpp (GGUF).
- No soporta tool calling ni function calling de forma explicita en la informacion disponible.
- No se documentan capacidades de agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado en editores Go: el adaptador rellena huecos entre el codigo antes y despues del cursor usando los tokens FIM, con una latencia mediana de 85 ms y p95 de 185 ms en un Mac Studio, adecuada para sugerencias en linea.
- Asistentes de codigo locales sin conexion: al ejecutarse en CPU tras la descarga y ocupar solo 7,5 MB el adaptador, permite autocompletado en entornos sin GPU ni red.
- Despliegue multi-especialidad en un solo proceso: mantener el base Qwen2.5-Coder-1.5B cargado y adjuntar este adaptador Go u otros adaptadores segun el lenguaje del fichero abierto, reduciendo el consumo de memoria frente a cargar modelos completos por lenguaje.
- Reparacion de codigo Go incompleto: el modelo se entreno sobre huecos de codigo real (dataset Go Fix SFT), por lo que puede usarse para sugerir la parte faltante de una funcion o expresion en tareas de refactorizacion asistida.
- Integracion en pipelines de CI para sugerencias: mediante llama.cpp con el GGUF Q4_K_M o Q8_0 y la API de completado FIM, se puede incorporar a herramientas de revision que propongan lineas faltantes.
- Evaluacion y experimentacion en investigacion: el autor publica metodologia de medicion (conjuntos fresh, regression y behavioral) y cifras de recuperacion exacta, lo que permite reproducir y comparar adaptadores FIM en Go.
- Prototipado rapido en portatiles: la variante MLX 4-bit (78 ms de mediana) permite probar autocompletado Go en equipos Apple Silicon con memoria limitada.

## Benchmarks y rendimiento

| Modelo | Fresh exact /200 | Regression exact /582 | Behavioral passes /107 | Passes within 250 ms /107 | HumanEval-X Go /146 | Mediana / p95 ms |
|---|---:|---:|---:|---:|---:|---:|
| Base Q8 | 100 | 221 | 48 | 45 | 129 | 157 / 462 |
| Base Q8 + LoRA | 118 | 280 | 53 | 53 | 129 | 85 / 185 |
| Fused BF16 | 114 | 275 | 53 | 53 | 129 | 95 / 229 |
| MLX 8-bit | 117 | 279 | 54 | 54 | 130 | 83 / 180 |
| MLX 4-bit | 101 | 252 | 49 | 49 | 126 | 78 / 160 |
| GGUF Q8_0 | 116 | 294 | 54 | 54 | 129 | 126 / 237 |
| GGUF Q4_K_M | 113 | 289 | 50 | 50 | 131 | 114 / 227 |

El adaptador recupero 118 de 200 huecos nuevos de forma exacta frente a 100 del base Q8, una diferencia pareada de +9 puntos porcentuales con intervalo del 95 % de +4,5 a +14 puntos (10.000 muestras bootstrap por repositorio). MLX 4-bit recupero 101, con +0,5 puntos e intervalo de -5 a +6. Las mediciones se hicieron en serie en un Mac Studio; las cinco primeras filas con una build local de oMLX y las filas GGUF con llama.cpp v1.1.1. El conjunto fresh usa dos huecos por proyecto de 100 repositorios Go adicionales sin solapamiento con el conjunto de fine-tuning. HumanEval-X incluye 146 tareas Go elegibles y los pases confirmados son cotas inferiores.

## Requisitos de hardware

- VRAM estimada: el adaptador requiere 7,5 MB adicionales sobre el base Qwen2.5-Coder-1.5B; en BF16 el base ocupa aproximadamente 3 GB, en Q8 alrededor de 1,6 GB y en Q4_K_M en torno a 1 GB (estimaciones derivadas del tamano del base, no publicadas por el autor).
- GPU recomendadas: no especificadas por el autor; el ejemplo de la model card se ejecuta en CPU. Cualquier GPU con 4 GB o mas de VRAM puede alojar el base en BF16.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y Apple Silicon con memoria unificada; el ejemplo del autor corre en CPU.
- Opciones de despliegue: Transformers + PEFT (LoRA), MLX (8-bit y 4-bit), llama.cpp (GGUF Q8_0 y Q4_K_M) y runtime oMLX.
- Latencia y throughput: mediana de 85 ms y p95 de 185 ms con LoRA sobre base Q8 en Mac Studio para 512 casos de editor Go; 78 ms de mediana con MLX 4-bit y 114 ms con GGUF Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fresh exact /200 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| OpenInline Go FIM 1.5B LoRA | 1,5B + LoRA 7,5 MB | no disponible | 118 | Apache 2.0 | HF (LoRA, BF16, MLX, GGUF) |
| Qwen2.5-Coder-1.5B Base (Q8) | 1,5B | no disponible | 100 | Apache 2.0 | HF |
| Fused BF16 OpenInline | 1,5B | no disponible | 114 | Apache 2.0 | HF |
| GGUF Q8_0 OpenInline | 1,5B | no disponible | 116 | Apache 2.0 | HF |

La comparativa interna del autor muestra que el adaptador supera al base Q8 en recuperacion exacta (+18 casos sobre 200) y en latencia (85 ms frente a 157 ms de mediana). No se dispone de comparacion con otros modelos FIM de Go en la informacion proporcionada.

## Limitaciones y advertencias

- Version experimental v0.1.0: el autor la marca como tal y no hay medicion de campo de aceptacion por parte de desarrolladores.
- El adaptador debe aplicarse solo sobre el base Qwen2.5-Coder-1.5B sin adaptar; aplicarlo a un checkpoint fusionado duplica la especializacion y los checkpoints Instruct y 7B son incompatibles.
- Los conjuntos de evaluacion fresh usan huecos cortos y seleccionados, potencialmente mas faciles que tareas reales de edicion.
- La recuperacion exacta mide coincidencia con el texto original; existen otras completaciones correctas no contabilizadas.
- Riesgo de alucinacion y de duplicacion de caracteres del sufijo: el autor recomienda preservar el espacio en blanco y comprobar duplicados al insertar la respuesta.
- En la comparacion Q8_0 frente a MLX 8-bit, 18 de los 20 casos discrepantes solo diferian en espacio en blanco circundante.
- El rendimiento depende del hardware y la cuantizacion; hay que probar en el equipo propio.
- No se documentan sesgos especificos ni limitaciones de idioma mas alla de la especializacion en Go.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias al ser experimental.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA
- Variante BF16 fusionada: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16
- Variante MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF
- Modelo base Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
