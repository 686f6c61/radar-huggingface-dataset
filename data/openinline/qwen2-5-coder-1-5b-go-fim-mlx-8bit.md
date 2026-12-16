# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit es un checkpoint cuantizado en 8 bits para MLX de un modelo especializado en autocompletado de codigo Go mediante fill-in-the-middle (FIM). Lo publica OpenInline, un proyecto centrado en completado local de codigo para editores, y deriva de Qwen2.5-Coder-1.5B Base de Qwen, sobre el que se ha entrenado un adaptador LoRA especifico para Go y ya fusionado en los pesos. La arquitectura subyacente es Qwen2 (transformer decoder-only) con 1.5B parametros y ventana de contexto de 32.768 tokens segun la familia base.

El modelo resuelve un problema muy concreto: sugerir codigo Go en la posicion del cursor usando el prefijo y el sufijo del fichero, con el formato de prompts FIM de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`). Esta pensado para ejecutarse en Apple silicon con `mlx-lm` y para integrarse en OpenInline u otros editores compatibles con prompts FIM de Qwen. La version 8-bit ocupa 1,64 GB de pesos y el repositorio completo 3,3 GB.

Su relevancia actual es practica: permite completado de codigo Go totalmente local en un Mac, sin GPU dedicada ni conexion a la nube, con un modelo pequeno y una licencia permisiva (Apache 2.0). No es un modelo generalista: es un especialista de un solo lenguaje y una sola tarea, con validaciones publicadas por el autor sobre exactitud de inserciones y riesgos de alucinacion de APIs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.5B (modelo base Qwen2.5-Coder-1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (familia Qwen2.5-Coder-1.5B) |
| Tipos de cuantizacion | 8-bit MLX affine, group size 64; tambien existe variante MLX-4bit y GGUF del mismo autor |
| Idiomas soportados | no disponible en la model card; el modelo esta especializado en codigo Go |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1,64 GB de pesos; repo de 3,3 GB |
| Libreria | mlx |
| Modelo base | OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16 |
| Datasets de entrenamiento | OpenInline/OpenInline-FIM, sumpterc/go-fix-sft |
| Pipeline | text-generation |
| Revision | v0.2.0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B Base y aplica un LoRA de rango 16 (alpha 32) sobre las proyecciones de atencion de las capas 16 a 27. El adaptador se entrena con 20.000 ejemplos y 320 actualizaciones; el checkpoint seleccionado (G07 step 320) consume 20.000 ejemplos, 305.884 tokens supervisados incluyendo EOS, procedentes de 3.674 proyectos. La composicion es 18.063 ejemplos de OpenInline-FIM y 1.937 ejemplos retenidos de Go Fix SFT. El adaptador se fusiona en los pesos BF16 y despues se convierte a MLX affine 8-bit con group size 64.

La innovacion tecnica principal no esta en la arquitectura sino en la especializacion: entrenamiento FIM para Go, seleccion de checkpoint sobre un panel de desarrollo separado y un procesador de completado propio (OpenInline 0.7.0 / 0.10.0) que gestiona espacios en blanco y el empalme con el sufijo. El autor advierte que el adaptador debe aplicarse sobre la arquitectura Base original y no sobre un checkpoint standalone ya fusionado, para evitar aplicar la actualizacion dos veces. Los modelos instruct y los adaptadores de otro tamano son incompatibles.

## Capacidades

- Generacion de codigo Go en modo fill-in-the-middle: completa una expresion o bloque a partir de prefijo y sufijo.
- Formato de prompts FIM de Qwen con etiquetas `fim_prefix`, `fim_suffix` y `fim_middle`.
- Generacion de texto autoregresiva con decodificacion greedy (temperatura 0) en los ejemplos de la model card.
- Integracion con `mlx-lm` mediante `load` y `stream_generate`, con sampler configurable.
- Uso previsto en editores de codigo compatibles con prompts FIM de Qwen, en particular OpenInline.
- Capacidad conversacional declarada en los tags (`conversational`), aunque la model card no documenta un uso conversacional.
- No se documentan tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado de Go en el editor: el modelo recibe el prefijo y el sufijo del fichero en el cursor y sugiere la insercion intermedia; encaja en editores que ya hablan el protocolo FIM de Qwen y se ejecuta localmente en Apple silicon.
- Asistente de refactorizacion local en macOS: con 1,64 GB de pesos cabe en memoria unificada de un Mac y permite completar funciones o corregir pequenos fragmentos sin enviar codigo a la nube.
- Generacion de tests unitarios en Go a partir del contexto del fichero: el modelo completa el cuerpo de un test cuando el prefijo contiene la firma y el sufijo el cierre del paquete.
- Relleno de cuerpos de funciones cortas: util para esqueletos de funciones donde el desarrollador ya ha escrito la firma y el retorno, y el modelo completa la logica intermedia.
- Integracion en pipelines de revision de codigo como sugeridor de parches: el autor ha entrenado con ejemplos de Go Fix SFT, orientados a correcciones, aunque la model card no garantiza calidad en ese flujo sin revision humana.
- Prototipado y aprendizaje de Go en entornos sin conexion: al ser un modelo pequeno y local, sirve para practicar con sugerencias en tiempo real en un portatil Apple.
- Evaluacion de tecnicas FIM y de cuantizacion MLX: el repositorio incluye checksums SHA-256, variantes 4-bit y GGUF, y scripts de entrenamiento y evaluacion publicos, lo que lo hace util como caso de estudio reproducible.

## Benchmarks y rendimiento

El autor publica dos evaluaciones propias, no comparables con benchmarks estandar como MMLU o HumanEval, centradas en exactitud de inserciones FIM sobre huecos de validacion.

Primera evaluacion: 1.536 huecos de validacion de 219 propietarios de repositorios, generacion serial greedy, base MLX 8-bit y procesador OpenInline 0.7.0.

| Modelo | Inserciones exactas | Tasa exacta | Ofertas visibles |
|---|---:|---:|---:|
| Q8 base | 454 | 29,56% | 1526 |
| Q8 base + G06 | 538 | 35,03% | 1529 |
| Q8 base + G07 | 574 | 37,37% | 1530 |

G07 (el checkpoint base del modelo aqui descrito) mejora a G06 v0.1.0 en 2,34 puntos porcentuales, con intervalo bootstrap pareado al 95% de +0,97 a +3,73 puntos.

Segunda evaluacion, con procesador OpenInline 0.10.0 y limite de 128 tokens, sobre 200 propietarios, 96 mascaras nuevas de identificadores cortos y casos controlados:

| Modelo | Natural /200 | Short /96 | Unwanted /21 (menor mejor) | Supported /144 | Guesses /72 (menor mejor) |
|---|---:|---:|---:|---:|---:|
| Q8 base | 69 | 70 | 3 | 28 | 72 |
| Q8 base + G06 | 77 | 68 | 3 | 20 | 72 |
| Q8 base + G07 | 78 | 72 | 3 | 18 | 72 |
| MLX-8bit | 79 | 73 | 3 | 18 | 72 |

El autor senala que estas cifras no establecen compilacion, aceptacion del usuario ni latencia interactiva. En la comprobacion BF16 separada de 1.678 prompts por modelo, 41 salidas directas del adaptador y 89 salidas base coincidieron con una ventana de codigo fuente consumida durante al menos 50 tokens consecutivos o 40 unidades lexicas; todos los emparejamientos largos del adaptador ocurrieron en prompts derivados del entrenamiento.

## Requisitos de hardware

- VRAM/memoria: 1,64 GB de pesos en 8-bit MLX; el repo completo ocupa 3,3 GB. La memoria total necesaria para inferencia es mayor por el contexto y el runtime de MLX, pero el autor no publica cifras de pico.
- Plataforma: disenado para Apple silicon (Mac con memoria unificada) mediante `mlx-lm`; no hay soporte documentado para CUDA en esta variante.
- GPU recomendadas: no aplica GPU dedicada; el requisito es un Mac con Apple silicon. Para CUDA habria que usar la variante GGUF o el checkpoint BF16 con otro runtime.
- Cabe en hardware de consumo: si, en cualquier Mac con Apple silicon con memoria unificada suficiente para 1,64 GB de pesos mas el contexto.
- Opciones de despliegue: `mlx-lm` (libreria declarada), `huggingface_hub` para descarga; el autor ofrece variantes GGUF y MLX-4bit para otros entornos.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica explicitamente que sus mediciones no establecen latencia interactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit | 1.5B | 32.768 tokens (familia base) | FIM en Go, MLX 8-bit | Apache 2.0 | Hugging Face, 66 descargas, 0 likes |
| Qwen/Qwen2.5-Coder-1.5B | 1.5B | 32.768 tokens | Codigo general multilingue | Apache 2.0 | Hugging Face, ampliamente usado |
| OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit | 1.5B | 32.768 tokens (familia base) | FIM en Go, MLX 4-bit | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF | 1.5B | 32.768 tokens (familia base) | FIM en Go, formato GGUF | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada, salvo las tablas internas del autor ya recogidas.

## Limitaciones y advertencias

- Alucinacion de APIs y endpoints de red: el autor advierte que el modelo puede inventar APIs y endpoints, cambiar la semantica del codigo, omitir un espacio inicial, repetir codigo cercano y reproducir texto fuente.
- No apto para ediciones desatendidas: la model card pide revisar cada sugerencia y comprobar identificadores, URLs, espacios en blanco y flujo de control antes de aceptarla.
- Adivinacion ante informacion ausente: en el panel del autor, el adaptador adivino en los 72 casos de informacion faltante (columna Guesses /72).
- Riesgo de memorizacion: en la comprobacion BF16, todos los emparejamientos largos del adaptador con codigo fuente consumido ocurrieron en prompts derivados del entrenamiento; el autor aclara que estas cifras no estiman extraccion en el mundo real.
- Alcance limitado a Go: es un especialista de un solo lenguaje; no se documenta rendimiento en otros lenguajes ni capacidades multilingues.
- Plataforma restringida: la variante MLX-8bit requiere Apple silicon y `mlx-lm`; para CUDA o CPU hay que usar GGUF u otra variante.
- Compatibilidad de adaptadores: no aplicar el LoRA sobre un checkpoint standalone ya fusionado (se aplicaria dos veces) ni sobre modelos instruct o de otro tamano.
- Evaluacion limitada: las cifras publicadas miden exactitud de inserciones en paneles internos y no establecen compilacion, aceptacion del usuario ni latencia interactiva.
- Licencia Apache 2.0: permisiva para uso comercial, pero el modelo base Qwen2.5-Coder-1.5B impone sus propios terminos, que deben revisarse.
- Idiomas soportados no disponibles en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16/tree/v0.2.0
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA/tree/v0.2.0
- Variante MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit/tree/v0.2.0
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF/tree/v0.2.0
- Modelo base Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Go Fix SFT: https://huggingface.co/datasets/sumpterc/go-fix-sft/tree/2437eac046ed6318d9b42d332b54ca516bdb5959
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Herramientas de entrenamiento OpenInline: https://github.com/OpenInline/training/tree/fa7225f0d2b5bd62fe83d36ea53ad9a4d04f3617
