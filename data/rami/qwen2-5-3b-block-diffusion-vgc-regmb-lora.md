# Rami/qwen2.5-3b-block-diffusion-vgc-regmb-lora

## Resumen

El modelo `Rami/qwen2.5-3b-block-diffusion-vgc-regmb-lora` es un adaptador LoRA que convierte a Qwen2.5-3B-Instruct en un modelo de lenguaje de difusión por bloques (block-diffusion) especializado en una única tarea: escribir equipos de seis Pokémon en formato Pokémon Showdown para el formato competitivo `gen9championsvgc2026regmb` (Champions VGC 2026, Regulation Set M-B), condicionado a una tasa de victoria objetivo. Lo desarrolla el autor identificado como Rami en el marco del proyecto Battle Factory of Porygon-Pi, que trata la construcción de equipos VGC como un problema de búsqueda.

La arquitectura de difusión por bloques y la función de pérdida provienen de Fast-dLLM v2 (Apache-2.0): bloques de 32 tokens decodificados en paralelo dentro de cada bloque y de izquierda a derecha entre bloques. A diferencia de Fast-dLLM v2 1.5B, el checkpoint de 3B no recibió preentrenamiento de difusión, por lo que este ajuste fino constituye su único entrenamiento en ese paradigma. El adaptador pesa 0,2 GB y entrena 59,9 millones de parámetros (1,9% del total).

Es relevante como ejemplo práctico de adaptación de un modelo autorregresivo estándar a decodificación por difusión mediante LoRA de bajo rango, y como caso de uso de generación estructurada condicionada a una métrica de rendimiento. Su alcance es muy acotado: dominio Pokémon VGC, idioma inglés y licencia de solo investigación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen2.5-3B-Instruct) adaptado a difusión por bloques según Fast-dLLM v2; LoRA sobre todas las proyecciones de atención y MLP más la fila de embedding `[MASK]` |
| Parametros totales | 3B (modelo base) + 59,9M entrenables en el adaptador (1,9%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-3B-Instruct; el autor no la especifica) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | en |
| Licencia | qwen-research (Qwen Research License Agreement): solo investigación y evaluación, sin uso comercial |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere la clase de modelo de difusión por bloques de Fast-dLLM v2 con los pesos de Qwen2.5-3B-Instruct |
| Rango LoRA | 32 (alpha 64, dropout 0) |
| Tamano del bloque de difusión | 32 tokens, decodificación paralela intra-bloque y secuencial entre bloques |
| Tamano del repositorio | 0,2 GB |
| Descargas / likes | 24 / 0 |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 y alpha 64 sobre todas las proyecciones de atención y MLP del transformer Qwen2.5-3B-Instruct, y entrena además la fila del embedding `[MASK]` (id 151665, sin uso en el checkpoint original). La decodificación sigue el esquema de Fast-dLLM v2: bloques de 32 tokens con máscaras complementarias, token shift y umbral de confianza 0,9; dentro de cada bloque los tokens se generan en paralelo y los bloques se resuelven de izquierda a derecha. La pérdida se calcula únicamente sobre los tokens de la respuesta.

Los datos de entrenamiento son 8.000 equipos en una sola época: 622 equipos reales del corpus del proyecto (Pikalytics, Limitless, VGCPastes), 5.192 equipos procedentes de las ejecuciones de búsqueda del propio proyecto y 2.186 equipos sintéticos legales. Cada prompt incluye la tasa de victoria medida en batalla o `unknown` (para equipos sin etiquetar y para el 15% de los etiquetados). La receta usa AdamW con tasa de aprendizaje 2e-4, warm-up del 3% y decaimiento lineal, batch 4, 2.000 pasos, bfloat16 y sin gradient checkpointing; el entrenamiento completo llevó 14 minutos en una NVIDIA H100 vía Modal.

## Capacidades

- Generación de texto estructurado: produce un paste de Pokémon Showdown con seis bloques de especie, objeto, habilidad, naturaleza y cuatro movimientos, sin puntos de estadística ni nivel.
- Condicionamiento por métrica: acepta una tasa de victoria objetivo con dos decimales o `unknown` como parte del prompt.
- Decodificación por difusión por bloques con generación por lotes (`generate_batch`) y caché de bloque opcional.
- Reproducibilidad determinista: con una fila, decodificación greedy y `exact=True`, reproduce token a token la salida de `model.generate` publicado.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido; no se documentan capacidades multilingües más allá del inglés.
- No se documenta soporte de conversación multi-turno ni de instrucciones generales: el modelo está sobreajustado a una plantilla de prompt concreta.

## Casos de uso

- Generación masiva de equipos candidatos para búsqueda evolutiva: usar `generate_batch` con 64 equipos por llamada (unas 22.500 unidades por hora en una H100) para alimentar un algoritmo de búsqueda que evalúe y seleccione equipos, tal como plantea el proyecto de origen.
- Filtrado previo en pipelines de construcción de equipos: generar lotes de equipos condicionados a una tasa de victoria objetivo y pasarlos por el validador de Showdown antes de simular batallas, reduciendo el espacio de búsqueda.
- Aumento de datos para entrenamiento de evaluadores: producir equipos sintéticos diversos como ejemplos negativos o positivos para entrenar un modelo de valoración de equipos.
- Investigación sobre modelos de difusión de lenguaje: emplear el adaptador como caso controlado para estudiar la adaptación de un transformer autorregresivo a decodificación por bloques con LoRA de bajo rango.
- Docencia y demostraciones de generación estructurada: ilustrar cómo condicionar la salida a una métrica numérica y cómo validar la legalidad de la salida con una herramienta externa.
- Pruebas de estrés de validadres de formatos: generar equipos con errores típicos (formas inventadas, violaciones de la cláusula de objeto) para comprobar la robustez del validador de Showdown.

## Benchmarks y rendimiento

Pérdida de validación (entropía cruzada media por token enmascarado de respuesta, 256 equipos reservados; misma receta y semilla en todas las filas):

| Modelo | Paso 500 | 1.000 | 1.500 | 2.000 |
|---|---|---|---|---|
| Este adaptador (Qwen2.5-3B + receta) | 0,980 | 0,832 | 0,720 | **0,682** |
| Qwen2.5-1.5B + la misma receta | 1,080 | 0,879 | 0,765 | 0,714 |
| Fast-dLLM v2 1.5B (con preentrenamiento de difusión) | 0,949 | 0,803 | 0,707 | 0,667 |

Legalidad bruta (64 muestras por configuración, objetivo `unknown`, temperatura 1, validadas con Showdown sin reparación): entre 27 y 37 de 64 en todas las configuraciones de muestreo, en torno al 50%, la misma tasa que el escritor de 1.5B. Los fallos son mayoritariamente formas inventadas (`Alcremie-Mega`), violaciones de la cláusula de objeto y movimientos o habilidades que una especie no puede tener.

Velocidad de generación (una H100, bfloat16, 64 equipos por configuración, unas 204 tokens por equipo):

| Muestreador | Segundos por equipo | Equipos por hora |
|---|---|---|
| `model.generate` publicado, un equipo por llamada | 3,65 | 990 |
| `generate_batch`, 1 por llamada | 3,30 | 1.090 |
| `generate_batch`, 8 por llamada | 0,88 | 4.100 |
| `generate_batch`, 32 por llamada | 0,24 | 14.700 |
| `generate_batch`, 64 por llamada | 0,17 | 21.100 |
| `generate_batch`, 64 por llamada, caché de bloque | 0,16 | 22.500 |

A un equipo por llamada, la H100 dedica unos 24 ms por forward pass de un bloque de 32 tokens, dominado por sobrecarga de lanzamiento y sincronización; el batching es la palanca principal. La caché de bloque apenas cambia el resultado en esta GPU. Contenedores H100 distintos difirieron hasta un 25% en la misma configuración, por lo que las diferencias menores deben leerse como ruido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base es de 3B parámetros y el adaptador añade 0,2 GB. En bfloat16, los pesos del modelo base rondan los 6 GB, a los que se suman activaciones y caché KV.
- GPU recomendadas: el autor reporta entrenamiento e inferencia en NVIDIA H100; también se documenta ejecución en `mps` (Apple Silicon) mediante el script de carga.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo ni cuantizaciones GGUF; no disponible.
- Opciones de despliegue: el adaptador requiere la clase de modelo de difusión por bloques de Fast-dLLM v2 con los pesos de Qwen2.5-3B-Instruct; el script `load_vgc_writer.py` construye ese modelo, fusiona el adaptador e incluye un muestreador por lotes. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de la sección de benchmarks; con batching de 64 se alcanzan 22.500 equipos por hora en una H100.

## Comparativa con modelos similares

| Modelo | Parámetros | Paradigma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador | 3B + 59,9M LoRA | Difusión por bloques (Fast-dLLM v2) | no disponible | qwen-research (solo investigación) | Hugging Face, 24 descargas |
| Fast-dLLM v2 1.5B | 1,5B | Difusión por bloques con preentrenamiento de difusión | no disponible | Apache-2.0 | Hugging Face (Efficient-Large-Model) |
| Rami/fast-dllm-v2-1.5b-vgc-regmb-lora | 1,5B + LoRA | Difusión por bloques, misma tarea VGC | no disponible | no disponible | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | Transformer autorregresivo | no disponible | qwen-research | Hugging Face |

En pérdida de validación, este adaptador (0,682) supera al escritor de 1.5B con la misma receta (0,714) pero queda ligeramente por detrás de Fast-dLLM v2 1.5B con preentrenamiento de difusión (0,667). En legalidad bruta, ambos escritores VGC rondan el 50%.

## Limitaciones y advertencias

- Licencia qwen-research: solo investigación y evaluación, prohibido el uso comercial.
- El modelo solo escribe en inglés y únicamente para el formato `gen9championsvgc2026regmb`; fuera de esa plantilla de prompt no hay garantía de comportamiento.
- Legalidad bruta en torno al 50%: la mitad de las salidas no pasan el validador de Showdown sin reparación; es obligatorio validar antes de usar cualquier equipo.
- No genera puntos de estadística ni nivel; el usuario debe añadir los spreads y validar el equipo.
- Riesgo alto de formas inventadas, violaciones de la cláusula de objeto y combinaciones de movimiento o habilidad ilegales.
- El checkpoint de 3B no tuvo preentrenamiento de difusión; este ajuste fino es su único entrenamiento en ese paradigma, lo que puede limitar la calidad de la decodificación frente a modelos con preentrenamiento específico.
- El muestreador publicado solo procesa la primera fila y detiene cada fila en el primer token de parada, por lo que genera un equipo por llamada; para lotes hay que usar `generate_batch`.
- Un umbral de confianza más bajo no compensa en modo batch, porque cada paso espera a la fila menos confiable del sub-bloque de 8 tokens.
- No se documentan sesgos específicos más allá de los heredados del modelo base; no disponible.
- No se documentan cuantizaciones ni soporte para frameworks de despliegue habituales, lo que complica su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rami/qwen2.5-3b-block-diffusion-vgc-regmb-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Fast-dLLM v2 1.5B: https://huggingface.co/Efficient-Large-Model/Fast_dLLM_v2_1.5B
- Escritor VGC previo de 1.5B: https://huggingface.co/Rami/fast-dllm-v2-1.5b-vgc-regmb-lora
- Proyecto Battle Factory of Porygon-Pi: https://github.com/Rami-Ismael/Battle-Factory-of-Porygon-Pi
