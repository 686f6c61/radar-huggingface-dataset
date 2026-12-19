# ninachaubal/Llama-3.2-Slama

## Resumen

Llama-3.2-Slama es una familia de cuatro checkpoints `LlamaForCausalLM` derivados de `unsloth/Llama-3.2-1B-Instruct` mediante un proceso de "outpainting" en el espacio de pesos (W = W_trunk + ΔW), generada por el autor ninachaubal con la herramienta Model Vending Machine (mvm v0.8.0) a partir de una especificación en Markdown, sin dataset de entrenamiento externo ni modelo profesor externo. La revision por defecto (`main`, etiquetada `2B`) tiene 1,85 mil millones de parametros con topologia de 16 capas y dimension oculta 2560; el resto de revisiones cubren 1,24B (16L·d=2048), 2,21B (32L·d=2048, doble profundidad) y 3,91B (16L·d=3840).

El interes tecnico reside en que demuestra un metodo de escalado de modelos pequenos en el espacio de pesos combinando crecimiento isometrico que preserva funciones, siembra de tangentes especialistas desde Theta-3B y entre 28 y 72 pasos locales de destilacion por consenso con AdamW y anclaje KL, sin preentrenamiento desde cero. Los resultados publicados en la model card muestran mejoras notables en BFCL v3 (function calling) respecto al tronco original, pasando de 21,00% a 35,50-37,50%, manteniendo el resto de benchmarks en un rango similar.

Es relevante ahora como ejemplo practico de sintesis de pesos y de reutilizacion de licencias derivadas de Llama 3.2, asi como por su enfoque reproducible mediante comandos mvm documentados. No obstante, el modelo tiene cero descargas y cero likes en el Hub, y los benchmarks se publican sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`LlamaForCausalLM`) |
| Parametros totales | 1.848.855.040 (revision `main` / `2B`); 1,24B (`1B`), 2,21B (`32L`), 3,91B (`4B`) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en `bfloat16` / safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | `safetensors` (libreria `transformers`) |

Topologia por revision:

| Revision | Parametros | Topologia |
|---|---|---|
| `1B` | 1,24B | 16L · d=2048 (32Q/8KV) |
| `main` / `2B` | 1,85B | 16L · d=2560 (40Q/10KV) |
| `32L` | 2,21B | 32L · d=2048 (32Q/8KV, doble profundidad) |
| `4B` | 3,91B | 16L · d=3840 (60Q/15KV) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estandar de la familia Llama 3.2, con atencion agrupada (GQA) y dimensiones escaladas respecto al tronco original de 16 capas y d=2048. El proceso de construccion parte del tronco congelado `unsloth/Llama-3.2-1B-Instruct` y aplica una suma aditiva de pesos W = W_trunk + ΔW, donde ΔW se genera mediante outpainting ortogonal de ancho o de profundidad. El autor indica que no se utiliza ningun dataset de entrenamiento externo ni modelo profesor externo; en su lugar, las matrices ΔW se siembran con tangentes especialistas derivadas de `weightspacelabs/theta-3B`, y se refinan con entre 28 y 72 pasos locales de AdamW sobre rollouts autoverificados por consenso con K=5 (mayoria@5 para matematicas, `ast.parse` para Python, JSON RFC-8259 para structured output), con anclaje KL para evitar deriva respecto al tronco.

La innovacion destacable es el propio pipeline mvm (Model Vending Machine v0.8.0), que compila un checkpoint a partir de una especificacion en Markdown y permite reproducir cada revision con comandos concretos (`mvm --arch llama --hidden-size 2560 --prompt-file spec.md --out ./slama-2B`, etc.). El crecimiento isometrico preserva funciones del tronco, de modo que el modelo expandido mantiene el comportamiento base antes de la especializacion. No se menciona RLHF, DPO ni decodificacion especulativa en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del tronco Llama 3.2 1B Instruct.
- Razonamiento de multiples pasos y cadenas de pensamiento (BBH evaluado en la model card).
- Resolucion de problemas matematicos basicos (GSM8K 4-shot).
- Generacion de codigo Python (HumanEval pass@1 y MBPP 3-shot).
- Function calling / tool calling: BFCL v3 con llamadas simples, multiples, paralelas y abstencion ante irrelevancia; mejora notable respecto al tronco (35,50% frente a 21,00%).
- Seguimiento de instrucciones con restricciones verificables (IFEval: 46,02% en `main`).
- Formato de chat compatible con la plantilla nativa de Llama 3.2, incluyendo `tools=[...]`.
- No se documentan capacidades de vision, audio, modo thinking explicito ni agentes autonomos mas alla del function calling.

## Casos de uso

- Function calling en asistentes de API: el salto en BFCL v3 (de 21,00% a 35,50% en `main`, y hasta 37,50% en `1B`) lo hace adecuado para prototipos de agentes que invocan herramientas en pipelines ligeros, donde el tronco original fallaba en llamadas paralelas y abstencion.
- Generacion de codigo asistida en entornos de desarrollo: con HumanEval pass@1 en torno al 27% y MBPP 3-shot cerca del 49%, sirve para autocompletado de funciones Python de baja complejidad o para validar pipelines de evaluacion, no para produccion critica.
- Extraccion estructurada con JSON: el entrenamiento con verificacion `ast.parse` y conformidad RFC-8259 sugiere uso en tareas de parsing de respuestas a JSON estricto, aunque no se publican benchmarks especificos de structured output.
- Investigacion en sintesis de pesos: la familia de cuatro checkpoints con topologias distintas (ancho y profundidad) y comandos mvm reproducibles la convierte en banco de pruebas para estudiar tecnicas de outpainting de pesos y destilacion por consenso.
- Evaluacion comparativa de escalado: util para medir el efecto de escalar ancho frente a profundidad en un mismo tronco (16L·d=2560 frente a 32L·d=2048) bajo benchmarks publicos.
- Despliegue en entornos con VRAM limitada: las revisiones de 1,24B y 1,85B pueden ejecutarse en GPUs de consumo en `bfloat16` o cuantizadas, sirviendo para demos locales de chat y evaluacion rapida.
- Seguimiento de instrucciones en tareas de formato: IFEval en torno al 46-50% permite usarlo en generacion con restricciones de formato moderadas, como resumenes con longitud maxima o listas con reglas.

## Benchmarks y rendimiento

Resultados publicados en la model card (bfloat16, `trust_remote_code=False`, sin destilacion de profesor externo):

| Checkpoint | Topologia | Params | MC Avg | BBH | GSM8K | MBPP | HumanEval | BFCL v3 | IFEval |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Llama-3.2-1B-Instruct (tronco) | 16L·d=2048 | 1,24B | 58,42% | 47,50% | 27,00% | 52,00% | 26,83% | 21,00% | 48,97% |
| Slama-1B (`1B`) | 16L·d=2048 | 1,24B | 58,08% | 44,50% | 25,50% | 50,00% | 26,22% | 37,50% | 46,31% |
| Slama-32L (`32L`) | 32L·d=2048 | 2,21B | 58,10% | 46,00% | 27,50% | 42,00% | 22,56% | 36,00% | 50,15% |
| Slama-2B (`main`) | 16L·d=2560 | 1,85B | 58,48% | 50,50% | 30,50% | 48,67% | 27,44% | 35,50% (36,50% nat) | 46,02% |
| Slama-4B (`4B`) | 16L·d=3840 | 3,91B | 58,32% | 48,50% | 28,50% | 46,67% | 26,83% | 22,50% (36,00% nat) | 48,38% |

Notas metodologicas declaradas por el autor: MC Avg promedia `acc_norm` en ARC-Easy (n=1.000), ARC-Challenge (n=1.172), PIQA (n=1.838) y HellaSwag (n=1.000); BBH es locked-test (n=200); GSM8K es 4-shot (n=200); MBPP sanitizado es 3-shot (n=150); HumanEval es pass@1 sobre los 164 problemas completos; BFCL v3 es locked-test AST (n=200) y la marca "(nat)" indica el uso de la plantilla nativa `tools=[...]`; IFEval es locked-test de precision estricta (n=225 prompts, 24 familias de reglas). El autor advierte que diferencias de 1-3 puntos en suites de n=150-225 estan dentro del ruido muestral. No hay verificacion independiente de estos numeros.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 3,7 GB para el checkpoint `main` (1,85B), 2,5 GB para `1B`, 4,4 GB para `32L` y 7,8 GB para `4B`, sin contar cache KV ni overhead del runtime.
- VRAM estimada con cuantizacion de 8 bits o 4 bits: no se publican cuantizaciones GGUF oficiales; en 4 bits el `main` rondaria 1 GB de pesos y el `4B` unos 2 GB, mas cache KV.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el `main` en `bfloat16`; RTX 3060, RTX 4090, A100 o H100 son suficientes. El `4B` en `bfloat16` requiere alrededor de 8-10 GB, por lo que cabe en RTX 4090 y en GPUs de datacenter.
- Cabe en GPU de consumo: si, en RTX 3060/4060 Ti/4090 para todas las revisiones si se cuantiza, y en `bfloat16` para las revisiones `1B`, `2B` y `32L`.
- Opciones de despliegue: `transformers` con `device_map="auto"`, `text-generation-inference` (etiqueta `text-generation-inference` en el Hub), y endpoints compatibles (`endpoints_compatible`). No se han publicado conversion a GGUF ni soporte de llama.cpp/Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v3 | IFEval | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Llama-3.2-1B-Instruct | 1,24B | no disponible | 21,00% | 48,97% | Llama 3.2 Community | Oficial Meta, ampliamente usado |
| Llama-3.2-Slama (`main`) | 1,85B | no disponible | 35,50% | 46,02% | Llama 3.2 Community | Hub, 0 descargas |
| Llama-3.2-3B-Instruct | 3,21B | no disponible | no disponible | no disponible | Llama 3.2 Community | Oficial Meta |
| Qwen2.5-1.5B-Instruct | 1,54B | no disponible | no disponible | no disponible | Apache 2.0 | Hub, ampliamente usado |
| gemma-2-2B-it | 2,61B | no disponible | no disponible | no disponible | Gemma Terms | Hub, ampliamente usado |

La comparativa directa con el tronco muestra que Slama mejora sustancialmente el function calling (BFCL v3) a costa de ligeras perdidas en MC Avg, BBH y MBPP. Frente a Llama-3.2-3B-Instruct, Slama-2B y Slama-32L tienen menos parametros y benchmarks no directamente comparables en la informacion disponible. No se dispone de datos de Qwen2.5 o gemma-2 en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un modelo de 1,85B derivado de un tronco de 1B y entrenado con destilacion local de pocos pasos, la tasa de alucinacion esperada es alta, especialmente en conocimiento factual y tareas de contexto largo.
- Sesgos conocidos: hereda los sesgos del tronco Llama 3.2 1B Instruct; no se documenta ninguna mitigacion adicional.
- Limitaciones de contexto: la longitud de contexto no se especifica en la model card, por lo que no debe asumirse la ventana nativa de Llama 3.2 sin verificacion.
- Idiomas: no se declaran idiomas soportados; el tronco es principalmente ingles, aunque Llama 3.2 tiene soporte multilingue limitado.
- Restricciones de licencia: la licencia Llama 3.2 Community impone obligaciones de atribucion (prefijo `Llama-3.2-` en derivados, ya aplicado en el nombre), politica de uso aceptable y condiciones para uso comercial a gran escala (mas de 700 millones de usuarios mensuales requieren licencia adicional de Meta).
- Caveats de produccion: los benchmarks son autoinformados por el autor, con muestras pequenas (n=150-225) y sin verificacion independiente; el modelo tiene 0 descargas y 0 likes en el Hub, creado y actualizado en diciembre de 2026; no se han publicado cuantizaciones GGUF ni pruebas de despliegue en llama.cpp/Ollama.
- Naturaleza sintetica: los pesos provienen de outpainting y destilacion local sobre un tronco congelado, no de preentrenamiento estandar; el comportamiento fuera de las tareas evaluadas puede degradarse de forma no documentada.
- No se declara soporte de tool calling fuera de la plantilla nativa de Llama 3.2; los resultados de BFCL v3 en `4B` caen a 22,50% sin la plantilla nativa, lo que indica sensibilidad al formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ninachaubal/Llama-3.2-Slama
- Repositorio mvm: https://github.com/ninachaubal/mvm
- Modelo base mvm-theta3b: https://huggingface.co/ninachaubal/mvm-theta3b
- Modelo base theta-3B: https://huggingface.co/weightspacelabs/theta-3B
- Modelo base Llama-3.2-1B-Instruct: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-1B/blob/main/LICENSE.txt
- Repositorio hermano solmo: https://huggingface.co/ninachaubal/solmo
- Repositorio hermano embiggened-gemma: https://huggingface.co/ninachaubal/embiggened-gemma
- EmbeddingGemma-2 (mencionado en la model card): https://huggingface.co/google/embeddinggemma-2
