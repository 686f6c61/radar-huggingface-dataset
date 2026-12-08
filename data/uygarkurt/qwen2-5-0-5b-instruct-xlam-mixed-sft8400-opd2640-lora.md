# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd2640-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd2640-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. El adaptador especializa un modelo de lenguaje muy pequeno (0,5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. Se entrena en dos fases: primero 8.400 actualizaciones de supervised fine-tuning (SFT) y despues 2.640 actualizaciones de on-policy distillation (OPD) usando Qwen2.5-3B-Instruct como profesor congelado.

El interes tecnico del artefacto no reside en el modelo base, sino en la metodologia: demuestra que es posible especializar un modelo de 0,5B en una tarea concreta (function calling) en una GPU de consumo y en apenas 2,2 horas de entrenamiento total. El resultado es un adaptador que mejora sustancialmente la precision de llamadas a herramientas frente al adaptador SFT inicial, aunque a costa de un comportamiento de abtencion muy agresivo.

Es un experimento de investigacion reproducible, no un modelo listo para produccion. La licencia no esta declarada, el repositorio no contiene pesos en formato completo (solo el adaptador LoRA) y los benchmarks publicados son agregados propios del autor, no resultados estandarizados. Su valor esta en servir como referencia para quien quiera replicar pipelines de post-entrenamiento de bajo coste sobre modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base); el adaptador LoRA anade un numero no disponible de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-0.5B-Instruct; el entrenamiento se limito a prompts de 640 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene pesos del adaptador en safetensors) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parametros con atencion causal estandar, RoPE y las optimizaciones habituales de la familia Qwen2.5. El adaptador LoRA se entrena en dos etapas secuenciales sobre el dataset uygarkurt/xlam-tool-calling-mixed, que combina ejemplos de tool calling con casos de abtencion (herramientas irrelevantes). La primera etapa realiza 8.400 actualizaciones de SFT (1,3 horas); la segunda continua ese adaptador con 2.640 actualizaciones de OPD (0,9 horas), en las que el estudiante aprende de las probabilidades por token que genera un profesor congelado Qwen2.5-3B-Instruct sobre sus propias respuestas. El tiempo total de entrenamiento reportado es de 2,2 horas, excluyendo carga de modelo y preparacion de datos.

La innovacion metodologica es el uso de on-policy distillation sobre un modelo de 0,5B con un profesor de 3B, un ratio 6:1 que resulta viable en una GPU de consumo. El adaptador final no requiere cargar el adaptador SFT por separado: los pesos LoRA del repositorio ya incorporan ambas fases. No se documentan detalles sobre hiperparametros LoRA (rango, alpha, dropout), composicion exacta del dataset ni estrategia de enmascarado de perdida.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato xLAM, con nombre de funcion y argumentos.
- Abtencion ante herramientas irrelevantes: el adaptador OPD esta entrenado para rechazar el uso de herramientas cuando no aplican (aunque con un sesgo muy marcado, ver limitaciones).
- Razonamiento multi-turno limitado, heredado del modelo base.
- Capacidades matematicas y de codigo basicas, propias de un modelo de 0,5B.
- No soporta vision, audio ni modalidades adicionales.
- No se documenta soporte de modo thinking ni etiquetas think.
- Capacidades multilingues muy limitadas: solo ingles declarado.

## Casos de uso

- Prototipado rapido de agentes con tool calling: el adaptador permite experimentar con function calling en una GPU de consumo antes de escalar a modelos mayores, validando prompts y esquemas de herramientas.
- Filtrado de relevancia de herramientas en pipelines de agentes: la cabeza de abtencion puede usarse como clasificador barato que decide si una consulta requiere invocar una herramienta o responder directamente.
- Enrutamiento de consultas en sistemas multi-herramienta: dado un conjunto de funciones disponibles, el modelo selecciona la adecuada o se abstiene, util como primera etapa en un pipeline con un modelo mayor como segunda etapa.
- Educacion e investigacion en post-entrenamiento: sirve como caso de estudio reproducible de SFT + OPD sobre modelos pequenos, con codigo en Post-Training Lab.
- Generacion de trazas sinteticas de tool calling: el modelo puede producir ejemplos de llamadas a funciones para aumentar datasets de entrenamiento de modelos mayores.
- Despliegue en entornos con recursos muy limitados: al ser un adaptador sobre 0,5B, cabe en CPU o GPUs integradas para tareas de clasificacion de intencion y extraccion de argumentos.
- Evaluacion comparativa de tecnicas de destilacion: util para medir el impacto de OPD frente a SFT puro en tareas de function calling.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (porcentajes; agregados propios, no estandarizados):

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| Adaptador SFT inicial | SFT 8.400 | 37,91% | 18,00% | 29,21% | 74,51% | 88,18% | 46,24% | 55,56% | 88,59% | 1,3 |
| SFT + OPD (este adaptador) | OPD 2.640 | 38,58% | 17,20% | 28,47% | 69,95% | 87,82% | 58,27% | 100,00% | 11,58% | 2,2 |

Notas: xLAM ETC es precision exacta de llamada a herramienta; xLAM FNA es precision de nombre de funcion; ambas sobre el split de test del dataset mixto (2.546 ejemplos evaluados, 743 omitidos por el limite de 640 tokens de prompt). BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt.

## Requisitos de hardware

- VRAM para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB; en 8-bit unos 0,5 GB; en 4-bit unos 0,3 GB. El adaptador LoRA anade una cantidad marginal. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.). Para entrenamiento, el autor reporta 2,2 horas totales en una GPU de consumo no especificada.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas e incluso en CPU.
- Opciones de despliegue: transformers con PEFT (carga del adaptador sobre el modelo base), llama.cpp y Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, vLLM y TGI tras fusionar pesos. El repositorio solo contiene el adaptador, por lo que es necesario fusionarlo antes de usar motores que no soporten PEFT.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-0.5B-Instruct) | 0,5B + LoRA | 32.768 tokens (base) | Especializado, con abtencion | no disponible | Hugging Face (adaptador) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens | Generico, sin especializar | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 tokens | Generico | Qwen Research License | Hugging Face |
| xLAM-1B / xLAM-7B (Salesforce) | 1B / 7B | no disponible | Especializado en function calling | CC-BY-NC / Apache segun variante | Hugging Face |

La comparativa es orientativa: los benchmarks del adaptador no son directamente comparables con los de xLAM o Qwen porque usan agregados propios del autor sobre un split concreto. El modelo base Qwen2.5-0.5B-Instruct tiene licencia Apache 2.0, pero la licencia del adaptador no esta declarada, lo que impide confirmar si se heredan los terminos del base.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial del adaptador. Verificar con el autor antes de cualquier despliegue en produccion.
- El modelo base es de 0,5B parametros: MMLU de 38,58%, MATH-500 de 17,20% e IFEval de 28,47% indican capacidades de razonamiento y seguimiento de instrucciones muy limitadas.
- Sesgo de abtencion severo: la tasa de Irrelevance cae del 88,59% al 11,58% tras OPD, lo que sugiere que el modelo rechaza llamadas a herramientas en casos donde deberia invocarlas. La metrica Relevance sube al 100%, pero el equilibrio entre ambas es dudoso.
- La precision exacta de tool calling (xLAM ETC) empeora tras OPD: baja de 74,51% a 69,95%, lo que indica un compromiso entre abtencion y precision.
- Solo ingles declarado; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Entrenamiento limitado a prompts de 640 tokens: 743 ejemplos del test fueron omitidos por exceder ese limite, lo que sugiere poca robustez con contextos largos.
- Riesgo de alucinacion alto, inherente a un modelo de 0,5B y agravado por el formato estructurado de tool calling.
- Los benchmarks son agregados propios del autor sobre subconjuntos seleccionados, no resultados estandarizados de MMLU, MATH-500 o BFCL completos.
- El repositorio no contiene pesos fusionados ni GGUF: hay que fusionar el adaptador manualmente para usar motores de inferencia que no soporten PEFT.
- Fecha de creacion futura (2026) y bajo numero de descargas (47): artefacto de investigacion reciente, sin validacion independiente conocida.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd2640-lora
- Adaptador SFT inicial: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor (Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio de codigo Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
