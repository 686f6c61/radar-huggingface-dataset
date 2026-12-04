# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.500.2287

## Resumen

El modelo `scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.500.2287` es un ajuste fino (fine-tune) del checkpoint instructivo de Meta Llama 3.2 3B, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: concretamente, el paso 500 de un entrenamiento planificado de 2.287 pasos, dentro de un brazo experimental denominado "SR" (branch `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`). El nombre del repositorio sugiere que el entrenamiento se ha realizado sobre el entorno ScienceWorld, un banco de pruebas de razonamiento científico y toma de decisiones secuencial para agentes.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parámetros reales almacenados en safetensors y un tamaño de repositorio de 7,2 GB (lo que corresponde a pesos en precisión de 16 bits). No se trata de un modelo listo para producción: es un artefacto de investigación que documenta un estado intermedio de entrenamiento, sin model card descriptiva de capacidades, sin evaluación publicada y sin garantías de calidad.

Su relevancia es, por tanto, acotada al ámbito de la reproducibilidad de experimentos de ajuste fino sobre Llama 3.2 3B en tareas de razonamiento agéntico. No hay descargas ni "likes" registrados en el momento de la consulta, y el pipeline no está declarado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama 3.2 3B-Instruct soporta 128.000 tokens, pero este fine-tune no lo declara) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de 3.600 millones de parámetros con atención por grupos (GQA) y tokenizador BPE de 128.256 entradas. El fine-tune se ha realizado con un tamaño de batch de 32 (indicado por `bs32` en el nombre) y un esquema de 2.287 pasos totales, de los cuales este checkpoint corresponde al paso 500 (aproximadamente el 21,8 % del entrenamiento planificado). El identificador `hA_ILSR.500.2287` y el sufijo `SR` apuntan a un brazo experimental dentro de un estudio de ablation o reproducibilidad; el repositorio `imagined-experience` sugiere entrenamiento sobre trayectorias o experiencias generadas en el entorno ScienceWorld.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o SFT. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El autor indica que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento, y el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad pero no la inferencia directa sin revisar dichos artefactos.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Llama 3.2 3B-Instruct.
- Razonamiento científico y toma de decisiones secuencial, presumiblemente reforzados por el entrenamiento en ScienceWorld (no verificado con evaluaciones).
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base Instruct lo soporta de forma nativa, pero el fine-tune no lo declara.
- Capacidades agénticas y razonamiento multi-paso: plausibles dado el dominio de entrenamiento, sin evidencia publicada.
- Capacidades multilingües: no disponibles; el modelo base cubre ocho idiomas oficiales (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), pero este fine-tune no lo especifica.
- Modo "thinking" o vision: no disponible; Llama 3.2 3B es solo texto.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el checkpoint permite reanudar o comparar el estado del paso 500 frente a otros brazos del estudio `imagined-experience`, usando la configuración en `resume/`.
- Investigación en razonamiento científico con agentes: adecuado para evaluar cómo evoluciona la competencia en ScienceWorld a lo largo del entrenamiento (paso 500 de 2.287).
- Análisis de dinámicas de entrenamiento: al ser un checkpoint intermedio, sirve para estudiar curvas de aprendizaje, olvido catastrófico o degradación de capacidades del modelo base.
- Baseline en estudios de ablation: comparar el brazo "SR" con otras ramas del mismo experimento bajo condiciones controladas de batch y pasos.
- Generación de texto asistida en dominios científicos: uso exploratorio en tareas de descripción de experimentos o razonamiento causal, con validación humana obligatoria.
- Docencia y formación: ejemplo práctico de cómo se publica un checkpoint intermedio con metadatos de reproducibilidad (hashes, commit, configuración).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (en torno a 9-10 GB en total con contexto moderado).
- Cuantización a 8 bits: ~3,6 GB de pesos; a 4 bits (GGUF Q4_K_M): ~2,2 GB.
- GPU recomendadas: NVIDIA A100 40 GB, H100 80 GB o L40S para inferencia en precisión completa con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para bf16 con contexto estándar.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores, especialmente con cuantización de 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers con `accelerate`. Para cuantización GGUF sería necesario convertir los safetensors previamente.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.500.2287 | 3,6 B | No disponible | Llama 3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128.000 tokens | Llama 3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128K con YaRN) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face |

La comparación directa con el modelo base es la más relevante: este checkpoint no declara mejoras verificadas sobre Llama 3.2 3B-Instruct y, al ser un estado intermedio de entrenamiento, es probable que su rendimiento general sea inferior al del modelo base en tareas fuera del dominio ScienceWorld. Frente a Qwen2.5-3B o Phi-3.5-mini, la diferencia principal es la licencia (Llama 3.2 frente a Apache 2.0 y MIT) y la ausencia de evaluación publicada.

## Limitaciones y advertencias

- Checkpoint intermedio: representa el 21,8 % del entrenamiento planificado; no es un modelo final y puede presentar capacidades incompletas o degradadas.
- Sin evaluación publicada: no hay benchmarks, ni métricas de calidad, ni comparación con el modelo base.
- Sesgos conocidos: hereda los sesgos de Llama 3.2 3B-Instruct, no documentados específicamente para este fine-tune.
- Riesgo de alucinación: elevado en dominios fuera de ScienceWorld y potencialmente agravado por el ajuste parcial.
- Limitaciones de contexto e idioma: no declaradas; se desconoce si el fine-tune preserva la ventana de 128K del modelo base.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial (incluida la cláusula de 700 millones de usuarios activos mensuales) y obligaciones de atribución ("Built with Llama").
- Reproducibilidad: solo se publican pesos; el estado del optimizador y la configuración completa están en `resume/`, lo que exige revisar el repositorio de GitHub para replicar el entrenamiento.
- Sin pipeline declarado: la integración con `transformers` o `vLLM` requiere configuración manual del tokenizador y de la plantilla de chat.
- Advertencia de producción: no recomendado para uso en producción sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hA_ILSR.500.2287
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ScienceWorld (entorno de referencia): no se ha proporcionado enlace en la información disponible.
