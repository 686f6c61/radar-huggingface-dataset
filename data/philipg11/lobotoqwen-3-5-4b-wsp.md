# philipg11/LobotoQwen-3.5-4B-WSP

## Resumen

LobotoQwen-3.5-4B-WSP es una edicion experimental de pesos de Qwen3.5-4B desarrollada por el autor independiente philipg11 dentro de un estudio de escalado de programacion en espacio de pesos (Weight-Space Programming, WSP). No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional: es una combinacion aritmetica de los pesos de Qwen3.5-4B-Base y Qwen3.5-4B-Instruct, aplicada de forma asimetrica por modulo, que preserva la arquitectura original y el numero de parametros (4.659.865.088 en safetensors).

El modelo aplica un vector de tarea derivado de la diferencia entre los checkpoints Base e Instruct, con multiplicadores distintos segun el grupo de pesos: 0,75 para las capas MLP, 0,80 para la atencion lineal DeltaNet, 1,10 para la self-attention completa, 0,85 para embeddings, normas y cabeza LM, y 1,00 (sin tocar) para el codificador visual y el modulo MTP. El resultado es un checkpoint BF16 que, segun el autor, reduce entre un 9 y un 25 por ciento los tokens generados en modo thinking, con mejoras de precision mixtas y no significativas tras correccion de Holm.

Su relevancia es fundamentalmente de investigacion: forma parte de una serie de escalado de 0,8B a 9B que documenta de forma preregistrada como se comporta esta tecnica de edicion de pesos a distintos tamanos. No es un modelo recomendado para produccion, sino una variante experimental para estudiar task arithmetic, compresion de cadenas de razonamiento y el efecto de editar selectivamente modulos de una arquitectura hibrida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 con atencion lineal DeltaNet y self-attention completa, mas codificador visual y modulo MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens de generacion en la evaluacion (max_model_len de 36.864 en vLLM); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 canonico; el autor indica que derivados GGUF/AWQ/MLX no estan cubiertos por las afirmaciones de benchmark sin evaluacion separada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B, un transformer hibrido que combina capas de atencion lineal DeltaNet (216 tensores afectados en la edicion) con capas de self-attention completa (48 tensores), ademas de un codificador visual (model.visual.*) y un modulo MTP (multi-token prediction), ambos mantenidos bit a bit identicos al Instruct. No hay reentrenamiento, ni splicing de capas, ni cambio en el numero de parametros.

La edicion se calcula en float32 y se vuelve a castear a bfloat16 con la formula W_editado,k = W_base,k + alpha_g * (W_instruct,k - W_base,k), donde alpha_g varia por grupo de pesos. Los multiplicadores son: 0,75 en MLP (acerca un 25 por ciento hacia Base), 0,80 en DeltaNet (un 20 por ciento hacia Base), 1,10 en self-attention completa (extiende el delta Base→Instruct un 10 por ciento), 0,85 en embeddings, normas y cabeza LM (un 15 por ciento hacia Base) y 1,00 en vision y MTP (sin tocar, y sin evaluar). No hay tensores sin emparejar. El checkpoint canonico es BF16 con huella f4f08a4d977278605246a5aa, identica al evaluado en A100/H100. No se documenta en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO en el mismo.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat de Qwen3.5.
- Razonamiento con modo thinking activable, con etiquetas think, y presupuesto de hasta 32.768 tokens de generacion.
- Razonamiento matematico (MATH-500) y cientifico de nivel avanzado (GPQA Diamond).
- Generacion de codigo (HumanEval+), con mejora reportada de +5,33 pp en modo thinking.
- Seguimiento de instrucciones estrictas (IFEval oficial).
- Conocimiento general y multidisciplinar (MMLU-Pro Fresh).
- Entrada de imagen y texto (pipeline image-text-to-text), aunque el codificador visual se mantiene sin editar y el autor lo marca como no testeado.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion proporcionada.

## Casos de uso

- Investigacion en task arithmetic: el modelo sirve como punto de dato en la serie de escalado 0,8B-9B para estudiar como se comporta la edicion asimetrica de pesos a distintos tamanos, comparando con los checkpoints Base e Instruct originales.
- Estudio de compresion de cadenas de razonamiento: dado que reduce los tokens generados en thinking entre un 9 y un 25 por ciento en varios benchmarks, es util para analizar el trade-off entre longitud de cadena y precision en tareas de matematicas y ciencia.
- Evaluacion de robustez de checkpoints editados: permite reproducir el protocolo preregistrado con vLLM 0.34.0, temperatura 1.0, top_p 0.95, top_k 20 y presence_penalty 1.5, y comparar con las tablas publicadas en el repositorio de resultados.
- Generacion de codigo en experiments controlados: con HumanEval+ como referencia, se puede usar para estudiar si la edicion de pesos mejora la resolucion de problemas de programacion en modo thinking sin reentrenar.
- Analisis de calibracion y perplejidad: la mejora reportada en WikiText-2 (de 12,20 a 11,02, un -9,72 por ciento) lo hace util para estudiar como afecta la edicion a la modelizacion del lenguaje.
- Docencia y divulgacion sobre edicion de pesos: al ser un checkpoint BF16 de 4,6B con receta reproducible y multiplicadores publicados, sirve para demostrar en clase o talleres como se construye un task vector y que efectos tiene por modulo.
- No se recomienda su uso en produccion ni en atencion al cliente, agentes o pipelines comerciales, dado el caracter experimental y las mejoras no significativas tras correccion estadistica.

## Benchmarks y rendimiento

Evaluacion generativa con vLLM 0.34.0 en BF16, presupuesto de 32.768 tokens, temperatura 1.0, top_p 0.95, top_k 20, presence_penalty 1.5, seed 42. La regla de puntuacion cap_closure_v1 asigna 0 a respuestas que agotan el limite o dejan la etiqueta think sin cerrar.

| Benchmark (n) | Thinking OFF (Instruct → Edit, Δ) | Thinking ON (Instruct → Edit, Δ) | Interaccion de modo (on − off) | Hits del limite 32K ON | Tokens de salida medios ON (%Δ) |
|---|---|---|---|---|---|
| MATH-500 (480) | 96,2% → 95,4% (-0,83 pp) | 94,6% → 95,6% (+1,04 pp) | +1,88 pp | 22 → 18 | -16,4% |
| IFEval oficial estricto (521) | 78,1% → 79,7% (+1,54 pp) | 89,6% → 89,4% (-0,19 pp) | -1,73 pp | 14 → 10 | -17,1% |
| HumanEval+ (base+plus) (150) | 76,7% → 74,0% (-2,67 pp) | 82,7% → 88,0% (+5,33 pp) | +8,00 pp | 0 → 0 | +18,0% |
| MMLU-Pro Fresh (500) | 75,2% → 74,2% (-1,00 pp) | 76,8% → 76,0% (-0,80 pp) | +0,20 pp | 30 → 21 | -25,3% |
| GPQA Diamond (198) | 71,2% → 67,7% (-3,54 pp) | 62,1% → 63,6% (+1,52 pp) | +5,05 pp | 58 → 48 | -9,4% |
| Media equilibrada de 5 benchmarks | -1,30 pp [-3,23, +0,62] | +1,38 pp [-0,38, +3,20] | +2,68 pp [+0,01, +5,37] | — | — |
| Media ponderada por item (n=1.849) | -0,65 pp [-2,22, +0,92] | +0,59 pp [-0,81, +2,00] | +1,24 pp [-0,87, +3,41] | — | — |

Evaluacion preregistrada en MLX (v3_preregistered): la precision de finalizacion fresca en 5 benchmarks (n=2.498) pasa de 52,96% a 53,92% (+0,96 pp, IC 95% [+0,20, +1,72], p_holm = 0,03442). La perplejidad en WikiText-2 sobre 100 fragmentos frescos de 512 tokens baja de 12,20 a 11,02 (-9,72 por ciento, mejora en 100 de 100 fragmentos). Ningun benchmark individual sobrevive a la correccion de Holm en la evaluacion generativa de 4B.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9,3 GB de pesos (tamano del repo) mas cache KV; con contexto de 32K se recomienda al menos 24 GB en total.
- GPU de datacenter: A100 y H100 son las plataformas usadas por el autor para el checkpoint canonico; el modelo esta evaluado con vLLM 0.34.0 en BF16.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) en BF16 con contexto moderado; en 16 GB requeriria cuantizacion, que no esta cubierta por las afirmaciones de benchmark.
- Opciones de despliegue: vLLM es la opcion recomendada por el autor (dtype bfloat16, language_model_only, max_model_len 36.864). No se documentan recetas para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El uso de modo thinking con hasta 32K tokens implica latencias altas y coste elevado por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LobotoQwen-3.5-4B-WSP | 4,66B | 32K en evaluacion | apache-2.0 | Hugging Face | Edicion de pesos experimental, mejoras no significativas tras Holm |
| Qwen/Qwen3.5-4B | no disponible | no disponible | no disponible | Hugging Face | Modelo Instruct original; referencia directa de la comparacion |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | no disponible | Hugging Face | Checkpoint Base usado para calcular el task vector |

No se dispone de datos de benchmarks de terceros (por ejemplo, Llama o Gemma de tamano similar) en la informacion proporcionada para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Las mejoras de precision en 4B son mixtas y ninguna supera la correccion de Holm; la media de 5 benchmarks en thinking ON es +1,38 pp con IC 95% [-0,38, +3,20], que cruza cero.
- En thinking OFF la media es -1,30 pp, es decir, el modelo puede empeorar respecto al Instruct en uso sin razonamiento explicito.
- El checkpoint canonico es BF16; las cuantizaciones GGUF, AWQ o MLX no estan cubiertas por las afirmaciones de benchmark sin evaluacion separada.
- El codificador visual y el modulo MTP se mantienen sin editar y el autor los marca explicitamente como no testeados; no hay garantia de comportamiento en tareas multimodales.
- Solo se declara soporte de ingles; no hay evaluacion multilingue.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible, pero al derivar de Qwen3.5-4B-Instruct hereda los sesgos y limitaciones del modelo base.
- La decodificacion greedy (temperatura 0.0) provoca bucles de repeticion severos en modo thinking, tanto en el Instruct original como en el editado; hay que usar los parametros de muestreo recomendados.
- La regla de puntuacion cap_closure_v1 penaliza con 0 las respuestas que agotan el limite de 32K o dejan la etiqueta think sin cerrar, lo que afecta especialmente a GPQA Diamond (48 hits en el editado).
- Licencia apache-2.0 permite uso comercial, pero el caracter experimental y la falta de validacion en produccion desaconsejan su despliegue en entornos reales.
- Modelo con 0 descargas y 0 likes en el momento de la ficha; no hay validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipg11/LobotoQwen-3.5-4B-WSP
- Modelo base Instruct: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio del estudio de escalado: https://github.com/phillyg17/qwen35-wsp-scaling
- Release v1.1 del estudio: https://github.com/phillyg17/qwen35-wsp-scaling/releases/tag/v1.1
- Resumen de resultados thinking (V4): https://github.com/phillyg17/qwen35-wsp-scaling/blob/v1.1/results/v4_thinking/V4_THINKING_SUMMARY.md
- Resumen de resultados parte 2 (V4): https://github.com/phillyg17/qwen35-wsp-scaling/blob/v1.1/results/v4_thinking/V4_PART2_SUMMARY.md
