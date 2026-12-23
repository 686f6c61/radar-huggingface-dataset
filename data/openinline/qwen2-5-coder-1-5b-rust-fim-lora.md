# OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA es un adaptador LoRA (PEFT) de 73,9 MB que se aplica sobre el modelo base Qwen/Qwen2.5-Coder-1.5B para especializarlo en autocompletado de codigo Rust mediante relleno de huecos (fill-in-the-middle, FIM). Lo desarrolla OpenInline, un proyecto que publica tambien una extension de VS Code y un servidor local (oMLX) para completado inline sin servicios en la nube.

El adaptador no modifica los pesos del modelo base: se carga con `PeftModel.from_pretrained` sobre una revision fijada de Qwen2.5-Coder-1.5B y puede desactivarse al cambiar de lenguaje, lo que permite reutilizar una unica base para varios lenguajes. El prompt utiliza los marcadores FIM nativos de Qwen: `fim_prefix`, `fim_suffix` y `fim_middle`.

Es relevante para desarrolladores que quieran autocompletado local de Rust con un modelo de 1,5B parametros ejecutable en portatil o Apple silicon, con licencia Apache 2.0 y sin dependencia de API externa. El autor publica tambien variantes BF16, MLX-8bit, MLX-4bit y GGUF del mismo adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-Coder-1.5B (transformer decoder-only) |
| Parametros totales | 1,5B en el modelo base; 73,9 MB de pesos del adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-1.5B) |
| Tipos de cuantizacion | BF16, MLX-8bit, MLX-4bit, GGUF (variantes publicadas por el autor) |
| Idiomas soportados | no disponible (especializado en codigo Rust) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`); variantes GGUF y MLX |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-Coder-1.5B, un transformer decoder-only con atencion causal estandar. El adaptador LoRA se aplica como modulo PEFT y se carga junto al modelo base sin fusionar pesos, de modo que el usuario puede activarlo o desactivarlo segun el lenguaje del fichero abierto.

El entrenamiento utiliza el dataset OpenInline/OpenInline-FIM, orientado a tareas de fill-in-the-middle con marcadores FIM de Qwen. El autor no detalla en la model card el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO. La evaluacion publicada se realiza con el editor OpenInline (filtros de editor) y con la metrica propia OpenInline Quality Score v0.1 (OQS), que mide decisiones correctas del editor sobre una mezcla ponderada de tareas, con una variante OQS-250 que exige completar en menos de 250 ms.

## Capacidades

- Autocompletado de codigo Rust en modo fill-in-the-middle usando los marcadores `fim_prefix`, `fim_suffix` y `fim_middle`.
- Generacion de texto y codigo en el dominio Rust (funciones, expresiones, fragmentos entre cursor y sufijo).
- Integracion con el editor OpenInline para VS Code mediante servidor local en `/v1` con plantilla `qwen`.
- Compatibilidad con servidores de inferencia que carguen adaptadores PEFT sobre el modelo base (por ejemplo oMLX en Apple silicon).
- Capacidad multilingue: no disponible; el adaptador esta especializado en Rust y el autor indica que puede desactivarse al cambiar de lenguaje.
- Tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada para este adaptador.

## Casos de uso

- Autocompletado inline en VS Code para proyectos Rust: el adaptador sugiere la continuacion entre el prefijo y el sufijo del fichero usando los marcadores FIM, con la ventaja de que las peticiones pueden quedarse en local si se usa un servidor propio.
- Servidor local de completado para equipos pequenos: desplegando Qwen2.5-Coder-1.5B con el adaptador en oMLX o en un servidor compatible con PEFT, se ofrece autocompletado Rust sin suscripcion ni nube.
- Generacion de tests unitarios en Rust: dado un prefijo con la firma de la funcion y un sufijo con el cierre del modulo, el modelo completa el cuerpo del test; el autor advierte de revisar expectativas porque a veces genera aserciones que pasan por casualidad.
- Relleno de funciones incompletas en refactorizaciones: el modo FIM permite completar el cuerpo de una funcion a partir de la firma y del codigo posterior, util en migraciones o reescrituras parciales.
- Asistente de codigo en entornos con requisitos de privacidad: al ejecutarse sobre el modelo base de 1,5B en cuantizacion 8 o 4 bits, cabe en portatiles y evita enviar codigo a terceros.
- Evaluacion comparativa de adaptadores por lenguaje: el diseno de un unico modelo base con adaptadores intercambiables permite comparar calidad de completado Rust frente a la base sin adaptador con la metrica OQS del autor.

## Benchmarks y rendimiento

El autor publica dos conjuntos de resultados propios (no benchmarks estandar como MMLU o HumanEval).

Replay de 720 prompts por build con filtros de editor OpenInline, base MLX 8-bit con y sin adaptador:

| Ejecucion | Natural /240 | Hechos soportados /160 | Paradas intactas /240 | Paradas faltantes /80 |
|---|---:|---:|---:|---:|
| Base | 31 | 103 | 127 | 0 |
| LoRA | 43 | 117 | 182 | 0 |

El autor indica que el decodificador en streaming de MLX omitio a veces un espacio inicial; un replay separado que preserva ese espacio sobre los mismos tokens generados eleva los aciertos exactos naturales de 43 a 77 sobre 240.

Comparativa de desarrollo con 2.256 casos Rust puntuados, build MLX 8-bit fusionado:

| Modelo | OQS | OQS-250 |
|---|---:|---:|
| Qwen2.5-Coder Base | 42,9 | 42,9 |
| Rust v0.1.0 | 54,3 | 54,3 |

Medido con OpenInline 0.11.0 y oMLX 0.8.5 en un Mac Studio, una peticion a la vez y cache desactivada. El autor indica que los checkpoints se seleccionaron sobre este panel de desarrollo con una sola semilla de entrenamiento.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 73,9 MB; el modelo base de 1,5B en BF16 ocupa aproximadamente 3 GB, en 8 bits alrededor de 1,6 GB y en 4 bits alrededor de 0,9 GB (estimacion a partir del tamano de parametros, no publicada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para BF16 o 2 GB para cuantizacion 4/8 bits; en el caso de Apple silicon, el autor usa MLX 8-bit en un Mac Studio.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o portatiles con GPU integrada de gama media-alta, siempre que se use cuantizacion.
- Opciones de despliegue: oMLX (Apple silicon, con carga de adaptadores LoRA sobre la base), transformers + peft, llama.cpp/Ollama con la variante GGUF publicada por el autor, y servidores compatibles con la API `/v1` de OpenAI para conectar VS Code.
- Latencia y throughput: el autor reporta que la variante OQS-250 obtiene la misma puntuacion que OQS (54,3), lo que indica que las decisiones correctas se completan dentro de 250 ms en su entorno Mac Studio; no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Rust FIM LoRA (sobre Qwen2.5-Coder-1.5B) | 1,5B base + 73,9 MB adaptador | no disponible | OQS 54,3 en Rust (panel propio) | Apache 2.0 | Hugging Face, variantes BF16, MLX y GGUF |
| Qwen2.5-Coder-1.5B (base) | 1,5B | no disponible | OQS 42,9 en el mismo panel | Apache 2.0 | Hugging Face |
| Alternativas de autocompletado Rust de 1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros adaptadores FIM de Rust en la informacion proporcionada.

## Limitaciones y advertencias

- El autor advierte de que el modelo a menudo propone codigo cuando falta un valor requerido; conviene contrastar las expectativas de los tests con evidencia independiente.
- Una expresion repetida puede hacer que una asercion pase independientemente de la correccion del codigo; hay que revisar los tests generados.
- En pruebas adicionales, algunas sugerencias sustituyeron una rotacion de bits por un desplazamiento o tragaron errores en lugar de propagarlos.
- El decodificador en streaming de MLX usado en las comprobaciones omitio a veces un espacio inicial; la indentacion debe verificarse en el runtime propio.
- El adaptador esta especializado en Rust; para otros lenguajes debe desactivarse y usar la base u otro adaptador.
- Los resultados publicados provienen de un panel de desarrollo propio con una sola semilla de entrenamiento y checkpoints seleccionados sobre ese mismo panel, por lo que pueden no generalizar.
- Riesgo de alucinacion y sesgos: no se documentan sesgos especificos; al ser un modelo de codigo de 1,5B, la fiabilidad en tareas complejas es limitada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-LoRA/blob/main/SHA256SUMS
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-8bit
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-MLX-4bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Rust-FIM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Documentacion: https://docs.openinline.dev/
- Guia oMLX: https://docs.openinline.dev/providers/omlx/#use-the-lora-with-an-existing-base
- Inicio rapido: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Definicion de OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
