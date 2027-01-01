# Omega-Factory/Muse-Glimmer-30B-Turbo-GGUF

## Resumen

Muse-Glimmer-30B-Turbo-GGUF es una colección de pesos cuantizados en formato GGUF del modelo multimodal `meta-models/Muse-Glimmer-30B`, distribuida por Omega-Factory bajo licencia Apache 2.0. El paquete incluye tres niveles de cuantización (`Q8_0`, `Q4_K_M` y `Q2_K`) más un codificador visual auxiliar (`Muse-Glimmer-30B-Turbo-mmproj-BF16.gguf`), lo que permite ejecutar inferencia de texto e imagen en `llama.cpp`, `llama-server` y Ollama.

El modelo original es un transformer denso de 52 capas con 27.854.794.240 parámetros según los metadatos del Hub (la model card cita 29.776.626.688) y una ventana de contexto de 131.072 tokens. La cuantización recomendada, `Q4_K_M`, ocupa 15,79 GB en disco frente a los 55,73 GB del baseline en BF16, es decir, una reducción del 71,7 %, sin pérdidas apreciables en las evaluaciones realizadas por el autor.

Su relevancia práctica reside en que hace viable un modelo multimodal de ~30.000 millones de parámetros en GPU de gama alta con memoria moderada, manteniendo capacidades de generación de texto, visión y razonamiento matemático con degradación mínima frente al modelo original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, ancho de FFN 19968 (sin recortar) |
| Parametros totales | 27.854.794.240 (metadatos del Hub); 29.776.626.688 (model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q2_K (imatrix); mmproj en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivo mmproj GGUF para visión) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con un FFN de ancho 19968 y una ventana de contexto de 131.072 tokens. La modalidad visual se resuelve mediante un componente `mmproj` separado, que en este repositorio se distribuye en BF16 y se carga junto con los pesos cuantizados mediante `llama-mtmd-cli` o `llama-server`.

Omega-Factory no entrena el modelo: produce cuantizaciones verificadas del base. Cada archivo está vinculado a un SHA-256, y el proceso de cuantización emplea una matriz de importancia (imatrix), técnica que reduce el error de cuantización preservando las activaciones más sensibles. La model card documenta paridad del chat template y evaluaciones emparejadas de precisión frente al baseline BF16 y frente a la cuantización alternativa de Unsloth. No se publican detalles del corpus de entrenamiento, volumen de tokens, dataset ni si hubo RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat (tag `conversational`).
- Comprensión de imagen (pipeline `image-text-to-text`) mediante el `mmproj` companion; admite peticiones con texto e imagen combinados.
- Razonamiento matemático y aritmético: el autor publica resultados en GSM8K y MATH-500 con el base.
- Razonamiento de sentido común y pregunta-respuesta de opción múltiple (evaluado en ARC-MC).
- Inferencia en `llama.cpp`, `llama-server` y Ollama, con compatibilidad con endpoints estándar.
- Soporte de offload completo a GPU (`-ngl 99`) y Flash Attention (`-fa on`).
- No se documentan capacidades de tool calling, function calling, uso de agentes o modo de razonamiento extendido en la información disponible.

## Casos de uso

- Atención al cliente multimodáil en inglés: el modelo puede atender conversaciones que incluyen capturas, fotos de producto o documentos escaneados, procesándolos en una ventana de 131.072 tokens que permite mantener historial largo sin truncar.
- Descripción y moderación de contenido visual: mediante `llama-mtmd-cli` o `llama-server` con `--mmproj` se puede clasificar o describir imágenes en lote dentro de un pipeline de revisión de contenido.
- Asistente de documentación técnica: dada una imagen de diagrama de arquitectura o un esquema, el modelo puede generar explicaciones en inglés combinando el contenido visual con preguntas del usuario.
- Despliegue en servidores modestos con `Q2_K`: con 11,10 GB en disco y pérdida documentada de 1,2 puntos en MATH-500 y GSM8K, resulta adecuado para entornos con presupuesto de VRAM estricto donde la exactitud matemática no sea crítica.
- Evaluación académica reproducible: los archivos incluyen SHA-256 y configuración de muestreo determinista (`temperature = 0.0`, `seed = 42`), lo que permite reproducir los resultados de ARC-MC, GSM8K y MATH-500 en experimentos comparativos.
- Servicio de inferencia local con Ollama: `ollama run hf.co/Omega-Factory/Muse-Glimmer-30B-Turbo-GGUF:Q4_K_M` permite levantar un endpoint conversacional sin infraestructura adicional para prototipos y pruebas internas.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluación emparejada, contexto 49152, N=500 por benchmark, `temperature = 0.0`, `seed = 42`, hardware 1× NVIDIA H200):

| Variante | Tamaño en disco | Compresión | ARC-MC | GSM8K | MATH-500 | Estado |
|---|---:|---:|---:|---:|---:|---|
| Base BF16 | 55,73 GB | 1,00x | 96,20 % | 96,80 % | 84,60 % | Línea base |
| Q8_0 | 29,61 GB | 1,88x | 96,40 % (+0,20 pp) | 96,40 % (-0,40 pp) | 84,80 % (+0,20 pp) | Casi sin pérdida |
| Q4_K_M (recomendado) | 15,79 GB | 3,53x | 96,40 % (+0,20 pp) | 96,40 % (-0,40 pp) | 84,80 % (+0,20 pp) | Recomendado |
| Q2_K | 11,10 GB | 5,02x | 95,60 % (-0,60 pp) | 95,60 % (-1,20 pp) | 83,40 % (-1,20 pp) | Edge restringido |

Comparativa emparejada frente a Unsloth Muse-Glimmer-30B (UD-Q4_K_XL), 1500 ítems totales:

| Benchmark | Omega Factory | Unsloth | Delta | IC 95 % |
|---|---:|---:|---:|---:|
| ARC-MC | 96,40 % | 96,60 % | -0,20 pp | [-1,62, +1,17] |
| GSM8K | 96,40 % | 97,20 % | -0,80 pp | [-2,04, -0,03] |
| MATH-500 | 84,80 % | 83,80 % | +1,00 pp | [-1,25, +3,34] |
| Agregado | 92,53 % | 92,53 % | +0,00 pp | — |

Velocidad medida por el autor en una única máquina (NVIDIA H200, prompt fijo, 128 tokens generados, 5 ensayos):

| Archivo | Tokens/s medidos |
|---|---:|
| Q4_K_M | 107,2 |
| Q8_0 | 84,9 |
| Q2_K | 129,0 |

## Requisitos de hardware

- VRAM medida por el autor para `Q4_K_M`: 16.457 MiB (aproximadamente 16,1 GB) en NVIDIA H200 con Flash Attention y offload completo.
- Tamaño en disco: 15,79 GB (`Q4_K_M`), 29,61 GB (`Q8_0`), 11,10 GB (`Q2_K`); el `mmproj` en BF16 añade peso adicional no cuantificado.
- GPU recomendadas: NVIDIA H200 o A100/H100 de 80 GB para contexto completo de 131.072 tokens y `Q8_0`; para `Q4_K_M` con contexto moderado bastan GPU de 24 GB o superiores siempre que la caché KV encaje.
- Cabida en GPU de consumo: `Q4_K_M` (16,1 GB de VRAM medidos con contexto 49152) no entra en una RTX 4090 de 24 GB con margen amplio; encajaría en una RTX 4090 solo con contexto reducido y cuantizaciones más agresivas como `Q2_K` (11,10 GB). Una RTX 3090/4090 de 24 GB es la opción realista de consumo más segura.
- Opciones de despliegue: `llama.cpp` (`llama-cli`), `llama-server`, `llama-mtmd-cli` para multimodal, y Ollama (`ollama run hf.co/...`). No se documenta soporte de vLLM ni TGI en este repositorio GGUF.
- Throughput medido en H200: 107,1 tokens/s de decodificación y 501,6 tokens/s de prompt con `Q4_K_M`; 129,0 tokens/s de decodificación con `Q2_K`.
- Latencia: no disponible como dato explícito; el throughput mostrado es por petición aislada, no bajo carga concurrente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Precisión agregada (ARC-MC, GSM8K, MATH-500) | Disponibilidad |
|---|---:|---:|---|---|---|
| Omega-Factory Muse-Glimmer-30B-Turbo GGUF Q4_K_M | 27,85 B (metadatos Hub) | 131.072 | Apache 2.0 | 92,53 % (1500 ítems) | GGUF en Hugging Face |
| Unsloth Muse-Glimmer-30B UD-Q4_K_XL | 27,85 B (base) | 131.072 | Apache 2.0 (base) | 92,53 % (1500 ítems) | GGUF en Hugging Face |
| Base BF16 Muse-Glimmer-30B | 27,85 B (metadatos Hub) | 131.072 | Apache 2.0 | 92,53 % calculado (96,20 / 96,80 / 84,60) | Safetensors en Hugging Face |

La comparativa con otros modelos de ~30 B fuera de la familia Muse-Glimmer no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo se reporta soporte de inglés; no se documentan capacidades multilingües.
- La model card no detalla sesgos conocidos ni composición del dataset de entrenamiento del modelo base.
- Riesgo de alucinación no cuantificado; el autor no publica evaluación de factibilidad en tareas factuales abiertas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original (`meta-models/Muse-Glimmer-30B`).
- Existe discrepancia entre el número de parámetros de los metadatos del Hub (27.854.794.240) y el citado en la model card (29.776.626.688), lo que puede afectar a estimaciones de memoria.
- Las mediciones de velocidad corresponden a una única máquina (H200), petición aislada y prompt fijo; no representan latencia bajo concurrencia ni en GPU de consumo.
- El tamaño de disco no equivale a VRAM necesaria: la caché KV escala con la longitud de contexto y el tamaño de lote, por lo que con 131.072 tokens el consumo de memoria puede superar ampliamente el tamaño del archivo.
- `Q2_K` degrada 1,2 puntos en GSM8K y MATH-500 frente al BF16; use `Q4_K_M` o superior si la exactitud matemática es crítica.
- El repositorio ocupa 176,8 GB, lo que obliga a descargar únicamente los archivos necesarios si el ancho de banda es limitado.
- En la comparativa frente a Unsloth, la diferencia en GSM8K (-0,80 pp) tiene intervalo de confianza estadísticamente significativo en contra de este build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Omega-Factory/Muse-Glimmer-30B-Turbo-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Página de release y benchmarks: https://omega-factory.ai/models/muse-glimmer-30b-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
