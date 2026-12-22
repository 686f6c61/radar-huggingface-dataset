# xiaoyuan1996/CueMem

## Resumen

CueMem es un adaptador LoRA sobre el modelo vision-lenguaje Qwen3.5-4B, desarrollado por Tencent, la Universidad de la Academia China de Ciencias y un investigador independiente, orientado a la tarea de descubrimiento de pistas visuales compartidas sin consulta (*query-free shared visual cue discovery*). Dado un conjunto barajado de imagenes y una instruccion generica de descubrimiento, el modelo recupera subconjuntos de imagenes (soportes) que comparten evidencia visual recurrente e interpretable, y genera una descripcion en chino de vocabulario abierto para cada pista.

El modelo aborda una limitacion de los VLM planos: serializar en una sola pasada autorregresiva la agrupacion de imagenes y la descripcion de pistas dificulta recuperar evidencia recurrente y dispersa entre distractores. CueMem separa la tarea en dos etapas acopladas: induccion de relaciones (convierte las interacciones Q/K de atencion completa en una matriz de afinidad a nivel de imagen, supervisada con etiquetas de pares de misma pista mediante BCE) y generacion condicionada por soporte (los soportes se decodifican de las afinidades aprendidas y se serializan como prefijo fijo para condicionar la descripcion).

El repositorio contiene el checkpoint LoRA final (semilla 42) usado en los resultados principales del paper, con un peso de repositorio de 0,3 GB y licencia Apache 2.0. Es relevante para investigacion sobre comprension visual a nivel de coleccion, organizacion de imagenes y evaluacion en el benchmark CueSel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (Qwen3.5-4B) con adaptador LoRA (PEFT); cabeza de relacion sobre capas de atencion completa |
| Parametros totales | No disponible (adaptador LoRA sobre Qwen3.5-4B; tamano de repo 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors; el modelo base en bfloat16 en el ejemplo de uso) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) + cluster_head.pt (estado de la cabeza de relacion) |
| Rango / alpha / dropout LoRA | 16 / 32 / 0.05 |
| Modulos objetivo LoRA | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Modelo base | Qwen/Qwen3.5-4B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

CueMem es un adaptador LoRA de rango 16 y alpha 32 con dropout 0,05 aplicado sobre los modulos de proyeccion de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj) de Qwen3.5-4B. Ademas del adaptador, incorpora una cabeza de relacion (`cluster_head.pt`) que contiene pesos de capa aprendibles y una temperatura (`log_tau`) sobre las capas de atencion completa del VLM.

El entrenamiento se realizo sobre el split de entrenamiento de CueSel, con 3.498 colecciones y 34.974 grupos de pistas segun el paper. La etapa de induccion de relaciones convierte las interacciones internas Q/K de atencion completa del VLM en una matriz de afinidad a nivel de imagen, supervisada con etiquetas de pares de misma pista mediante entropia cruzada binaria (BCE), produciendo una geometria de imagenes inducida por pista. La etapa de generacion condicionada por soporte decodifica los soportes a partir de las afinidades aprendidas (por defecto, propagacion de afinidad con preferencia igual a la mediana de las afinidades fuera de la diagonal; el paper tambien evalua decodificadores jerarquico, espectral, DBSCAN y k-medoids) y serializa cada soporte como prefijo fijo para condicionar la generacion de la descripcion de la pista.

## Capacidades

- Descubrimiento de pistas visuales compartidas sin consulta en colecciones de imagenes barajadas.
- Recuperacion de subconjuntos de imagenes (soportes) que comparten evidencia visual recurrente.
- Generacion de descripciones de pistas en chino de vocabulario abierto.
- Induccion de relaciones a nivel de imagen mediante interacciones Q/K de atencion completa.
- Decodificacion de soportes mediante propagacion de afinidad (y otros decodificadores de clustering evaluados en el paper).
- Procesamiento de entradas imagen-texto con prompt conversacional en chino.
- No cubre localizacion espacial de pistas ni mascaras de segmentacion (solo soportes a nivel de imagen).
- No esta orientado a VQA general ni a captioning generico fuera de la tarea de descubrimiento de pistas.

## Casos de uso

- Organizacion de colecciones fotograficas: agrupar automaticamente imagenes de un archivo desordenado por pistas visuales recurrentes (apariencia, objeto, instancia, escena, textura) y obtener una descripcion en chino de cada grupo para etiquetado o curacion.
- Investigacion en comprension visual a nivel de coleccion: utilizar el modelo y el benchmark CueSel para estudiar y comparar metodos de descubrimiento de pistas compartidas con soportes interpretables a nivel de imagen.
- Evaluacion y fine-tuning en CueSel: partir del adaptador y del split de test (510 colecciones, 38.878 grupos de pistas) para medir rendimiento o ajustar el modelo a dominios especificos.
- Analisis de catalogos de producto: detectar patrones visuales compartidos entre imagenes de un catalogo barajado (por ejemplo, acabados, texturas o escenas recurrentes) y generar descripciones para revision humana.
- Curacion de datasets de vision: identificar subconjuntos de imagenes con evidencia visual comun para deduplicar, estratificar o construir conjuntos de evaluacion.
- Exploracion de medios y archivo documental: recuperar grupos de imagenes con pistas visuales comunes en fondos de archivo para facilitar la busqueda y la clasificacion asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el benchmark CueSel (split de test con 510 colecciones y 38.878 grupos de pistas) y el paper arXiv:2612.30400 como fuente de los resultados principales, pero no incluye cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El ejemplo de uso carga Qwen3.5-4B en bfloat16 con `device_map="auto"`, lo que requiere aproximadamente 8-10 GB de VRAM solo para los pesos del modelo base, mas el adaptador LoRA y el estado de la cabeza de relacion.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano del modelo base (4B en bfloat16), cabria en GPU consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) y en GPU de datacenter (A100, H100) con holgura.
- Cabe en GPU consumer: previsiblemente si en GPU con 16 GB o mas en bfloat16; no confirmado en la informacion disponible.
- Opciones de despliegue: el ejemplo oficial usa `transformers` (con `Qwen3_5ForConditionalGeneration` y una version reciente de transformers instalada desde main), `peft` y `accelerate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos de descubrimiento de pistas visuales ni con VLM de proposito general. Como referencia estructural, el modelo se apoya en Qwen3.5-4B como base y se distribuye como adaptador LoRA, pero no se aportan datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Solo predice soportes a nivel de imagen; no realiza localizacion espacial de pistas ni genera mascaras de segmentacion.
- Uso fuera de alcance: decisiones de alto riesgo o criticas para la seguridad, y despliegue autonomo sin revision humana.
- No esta disenado para VQA general ni captioning generico fuera de la tarea de descubrimiento de pistas.
- El procesamiento de imagenes personales sensibles requiere consentimiento y gobierno de datos adecuados.
- Idiomas: prompts y descripciones de pistas solo en chino; no se declara soporte multilingue.
- Riesgo de alucinacion en las descripciones de pistas: no se documentan tasas de error en la informacion disponible.
- Sesgos conocidos: no disponible.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes; no se documentan restricciones adicionales en la informacion disponible.
- Dependencia de una version reciente de `transformers` instalada desde main para Qwen3.5, lo que puede afectar a la reproducibilidad en produccion.
- El repositorio incluye `trainer_state.pt` como archivo opcional no necesario para inferencia.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/xiaoyuan1996/CueMem
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset / benchmark CueSel: https://huggingface.co/datasets/xiaoyuan1996/CulSel
- Paper (arXiv): https://arxiv.org/abs/2612.30400
