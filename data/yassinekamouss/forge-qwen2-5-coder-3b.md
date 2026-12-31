# yassinekamouss/forge-qwen2.5-coder-3b

## Resumen

Forge-Qwen2.5-Coder-3B es un ajuste fino de tipo QLoRA sobre el modelo base Qwen/Qwen2.5-Coder-3B-Instruct, desarrollado por el usuario de Hugging Face yassinekamouss. El objetivo es especializar un modelo compacto de 3.09B parámetros en tareas de ingeniería de software y DevOps, cubriendo seis dominios: análisis de código, revisión de pull requests, depuración, generación de comandos de shell, documentación y generación de tests.

El ajuste se realizó con QLoRA de 4 bits NF4 con doble cuantización (r=16, alpha=32) y enmascaramiento de pérdida solo en respuestas, lo que permite reutilizar el modelo base con un adaptador PEFT ligero. El repositorio distribuye tanto el adaptador LoRA en safetensors como una versión fusionada y cuantizada a 8 bits en GGUF (3.06 GB) lista para Ollama y llama.cpp.

Su relevancia actual reside en que ofrece un modelo pequeño, desplegable en hardware de consumo, orientado a tareas concretas de desarrollo con reducciones de perplejidad reportadas por el autor en todos los dominios entrenados, la mayor en detección de vulnerabilidades (-89.45%). La licencia Apache 2.0 y el soporte de Ollama facilitan su evaluación rápida en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-3B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 3.09B (según la model card; el recuento de parámetros de HF no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | QLoRA 4-bit NF4 double-quant para entrenamiento; GGUF Q8_0 para inferencia |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA) y GGUF (Q8_0, 3.06 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de 3.09B parámetros. Sobre él se aplicó un ajuste fino con QLoRA en precisión de 4 bits NF4 con doble cuantización, usando rango r=16 y alpha=32, y enmascaramiento de pérdida restringido a las respuestas (response-only loss masking). El repositorio contiene el adaptador LoRA sin fusionar en `lora_adapter/adapter_model.safetensors` y una versión fusionada y cuantizada a 8 bits en GGUF.

El entrenamiento cubre seis dominios de agente de ingeniería de software y DevOps, cada uno con un dataset de referencia: análisis de código con PrimeVul (detección de vulnerabilidades y CWE), revisión de código con diffs de PR de GitHub, depuración con generación de parches en formato unified diff, DevOps con NL2SH-ALFA (lenguaje natural a comandos de shell), documentación con CodeSearchNet y generación de tests con TestGenEval (tests unitarios de pytest). La model card no detalla el número de tokens de entrenamiento, la composición exacta de los datasets ni si hubo fases de RLHF o DPO. El único dato de entrenamiento reportado son las reducciones de perplejidad por dominio: -89.45% en code-analysis, -37.67% en code-review, -17.68% en debugging, -42.22% en devops, -57.75% en documentation y -8.67% en test-generation.

## Capacidades

- Análisis de código y detección de vulnerabilidades: identificación de debilidades de seguridad y clasificación CWE (dataset PrimeVul).
- Revisión de código: generación de comentarios accionables sobre diffs de pull requests de GitHub.
- Depuración: diagnóstico de causa raíz de fallos y generación de parches mínimos en formato unified diff.
- DevOps: traducción de instrucciones en lenguaje natural a comandos de shell seguros (dataset NL2SH-ALFA).
- Documentación: generación de documentación para desarrolladores basada en código (CodeSearchNet).
- Generación de tests: creación de tests unitarios con pytest (TestGenEval).
- Conversación multi-turno: el repositorio está etiquetado como `conversational` y la configuración de Ollama incluye plantilla ChatML y tokens de parada.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` de Hugging Face.
- Capacidad multilingüe: no disponible; el modelo está etiquetado solo para inglés.

## Casos de uso

- Revisión automatizada de pull requests: el modelo genera comentarios sobre diffs de GitHub, adecuado para integrarse en pipelines de CI que comenten incidencias en cada PR antes de la revisión humana.
- Detección de vulnerabilidades en código: dado el dominio entrenado con PrimeVul, puede usarse como primera barrera en análisis estático complementario para señalar posibles CWEs en fragmentos de código.
- Asistente de depuración en local: con su tamaño compacto y la versión GGUF Q8_0 (3.06 GB), un desarrollador puede ejecutarlo con Ollama en su estación de trabajo para diagnosticar fallos y proponer parches mínimos sin enviar código a servicios externos.
- Generación de comandos de shell seguros: traducir peticiones en lenguaje natural a comandos de shell en entornos de administración de sistemas, con el prompt y la temperatura=0.2 configurados para reducir variabilidad.
- Generación de tests unitarios en pipelines: crear esqueletos de tests de pytest para funciones o módulos nuevos como paso previo en CI, reduciendo el trabajo manual de cobertura inicial.
- Documentación técnica automatizada: generar docstrings y documentación de módulos para repositorios internos, útil en proyectos con documentación desactualizada.
- Evaluación rápida en investigación: por su despliegue sencillo con Ollama y su licencia Apache 2.0, sirve como punto de partida para experimentos de agentes de software en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta reducciones de perplejidad por dominio respecto al modelo base:

| Dominio | Dataset | Reducción de perplejidad |
|---|---|---|
| code-analysis | PrimeVul | -89.45% |
| code-review | GitHub PR Diff | -37.67% |
| debugging | Diagnóstico y parches | -17.68% |
| devops | NL2SH-ALFA | -42.22% |
| documentation | CodeSearchNet | -57.75% |
| test-generation | TestGenEval | -8.67% |

No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. La versión distribuida es GGUF Q8_0 de 3.06 GB, por lo que su huella de pesos es de aproximadamente 3 GB en memoria, más overhead de contexto.
- GPU recomendadas: no disponible; al tratarse de un modelo de 3.09B parámetros, el despliegue es viable en GPU de consumo, pero no hay recomendaciones oficiales en la model card.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con al menos 4-6 GB de VRAM para la cuantización Q8_0 (estimación no confirmada en la información). No hay datos específicos de modelos como RTX 4090.
- Opciones de despliegue: Ollama (comando `ollama run hf.co/yassinekamouss/forge-qwen2.5-coder-3b:Q8_0` o mediante el `Modelfile` incluido), llama.cpp con el GGUF, y la librería PEFT con el adaptador LoRA sobre el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Forge-Qwen2.5-Coder-3B | 3.09B | No disponible | Apache 2.0 | HF (adaptador PEFT + GGUF) |
| Qwen2.5-Coder-3B-Instruct (base) | 3.09B | No disponible en la información | Apache 2.0 | HF |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de resultados de benchmarks ni de otros modelos comparables de ajuste fino QLoRA de 3B para software engineering y DevOps.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo no incluye mecanismos de verificación; en dominios de seguridad (CWE) o comandos de shell, las salidas deben revisarse antes de aplicarse, especialmente en entornos de producción.
- Idioma: solo inglés; no hay soporte declarado para castellano ni otros idiomas.
- Longitud de contexto: no disponible; la model card no especifica la ventana de contexto, lo que limita la estimación de su uso en repositorios grandes.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el modelo base Qwen2.5-Coder-3B-Instruct también debe cumplir su licencia.
- Caveats de producción: el modelo tiene 0 descargas y 1 like en Hugging Face, y las métricas de rendimiento se limitan a reducciones de perplejidad reportadas por el autor sin validación externa ni benchmarks estandarizados. El recuento de parámetros de HF no está verificado y el tamaño de 3.09B proviene de la model card.
- La cuantización Q8_0 y la configuración con temperatura=0.2 son las únicas validadas en el repositorio; otras configuraciones no han sido evaluadas.

## Enlaces

- Hugging Face: https://huggingface.co/yassinekamouss/forge-qwen2.5-coder-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Paper o blog del modelo: no disponible
- Repositorio de código o demo: no disponible
