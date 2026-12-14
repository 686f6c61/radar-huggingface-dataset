# PowerMachine/HAKO-v1

## Resumen

HAKO-v1 (Hybrid Attention Kohonen Orchestrator) es un sistema experimental publicado por el usuario PowerMachine en Hugging Face. No se trata de un modelo de lenguaje entrenado de forma convencional, sino de un pipeline de orquestación que combina un núcleo de mapas autoorganizados de Kohonen (GHSOM, CPNN, BKN, DASOM) con capas de atención MoE, razonamiento mediante Tree-GNN, recursión en cadena con fusión beta, una capa generativa basada en difusión DDPM y un bucle de "pensamiento" cíclico de cuatro pasos. Todo ello se construye sobre dos modelos congelados y cuantizados: Qwen2.5-0.5B en int4 ONNX y granite-4.0-1b en AWQ grupo 32 ONNX, ambos de AMD.

El interés del proyecto es fundamentalmente de investigación: propone una arquitectura híbrida poco convencional en la que el conocimiento proviene de fuentes congeladas y el sistema añade mecanismos de enrutamiento, crecimiento jerárquico y autotuning con garantías de estabilidad (controlador Robbins-Monro, EWC-QAC, barrera ABMO, ensemble ortogonal y optimización bayesiana GP-PGO). La model card afirma que las demostraciones matemáticas residen en los docstrings del código y se verifican numéricamente en una suite de 15 tests antes de cualquier entrenamiento o publicación.

El repositorio ocupa aproximadamente 0,1 GB y no registra descargas ni interacciones en el momento de la consulta. No hay información pública sobre resultados de benchmarks, idiomas soportados ni licencia, lo que limita seriamente su evaluación para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: núcleo Kohonen (GHSOM + CPNN + BKN + DASOM), atención MoE, Tree-GNN, recursión en cadena con fusión beta, capa generativa DDPM y orquestador cíclico |
| Parametros totales | no disponible (el sistema no entrena pesos base; usa fuentes congeladas Qwen2.5-0.5B y granite-4.0-1b) |
| Parametros activos | no disponible (existe enrutamiento tipo MoE, pero no se publica el recuento de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Fuentes congeladas en int4 ONNX (Qwen2.5-0.5B) y AWQ grupo 32 ONNX (granite-4.0-1b); la descomposición preserva la cuantización |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (fuentes congeladas), descompuestas en `int4_proto`, `int4_xi`, claves de experto `K` y adaptadores; estado propio del sistema en checkpoints comprimidos |

## Arquitectura y entrenamiento

La arquitectura es un ensamblaje de mecanismos heterogéneos. El núcleo es un conjunto de mapas autoorganizados jerárquicos (GHSOM) con cabezas CPNN, BKN y DASOM, apoyados en K-Means++ y Lloyd para la inicialización y en una densidad de plateau bidimensional. Sobre ese núcleo se sitúan dos mecanismos de atención: un MoE con cross-attention y un Tree-GNN con razonamiento guiado por distribución de Dirichlet y argumento de punto fijo de Brouwer. La recursión en cadena con fusión beta conecta ambos, y una capa DDPM con currículo tipo juego actúa como generador.

El entrenamiento se organiza en fases (0 a 4) ejecutadas por `run_all.py`, con un presupuesto declarado de aproximadamente una hora. No se especifican volúmenes de tokens, composición del dataset ni si hubo RLHF o DPO; el sistema parte de fuentes congeladas y aprende adaptadores y parámetros de enrutamiento. El enrutador usa REINFORCE con Gumbel-Softmax, y el autotuning se apoya en un controlador Robbins-Monro para hiperparámetros, EWC-QAC con recorte de Fisher, una puerta de crecimiento CRB, una barrera logarítmica ABMO, un ensemble ortogonal con PID y optimización GP con expected improvement y L-BFGS. La tokenización es byte-BPE paralela con recuentos exactos fragmentados.

## Capacidades

- Generación de texto y razonamiento: heredada de las fuentes congeladas Qwen2.5-0.5B y granite-4.0-1b, limitada por su tamaño.
- Enrutamiento y orquestación: bucle de pensamiento cíclico de cuatro pasos con cota de terminación declarada.
- Razonamiento estructurado: Tree-GNN con distribución de Dirichlet y argumento de Brouwer para garantizar existencia de solución.
- Generación mediante difusión: capa DDPM con currículo de juego.
- Autotuning en tiempo de ejecución: controlador Robbins-Monro, EWC-QAC, puerta CRB, barrera ABMO, ensemble ortogonal y optimización bayesiana.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: el orquestador cíclico sugiere soporte interno, pero no se documenta una interfaz de agentes.
- Capacidades multilingües: no disponible.
- Capacidades especiales: telemetría en cinco flujos JSONL (learning, routing, orchestration, diffusion, thinking) y verificación numérica de propiedades matemáticas.

## Casos de uso

- Investigación en arquitecturas híbridas: el sistema sirve como banco de pruebas para estudiar la interacción entre mapas autoorganizados, atención MoE y razonamiento gráfico, con telemetría detallada por flujo.
- Experimentación con autotuning estable: el controlador Robbins-Monro, la barrera ABMO y el ensemble ortogonal permiten evaluar técnicas de ajuste con garantías de estabilidad en entornos de recursos limitados.
- Validación de propiedades matemáticas: la suite `tests/test_math_properties.py` con 15 comprobaciones numéricas es reutilizable como referencia para verificar lemas y teoremas en sistemas similares.
- Prototipado de enrutamiento con REINFORCE y Gumbel-Softmax: el módulo `orchestrator/router.py` puede estudiarse de forma aislada para experimentos de selección de expertos.
- Estudio de crecimiento jerárquico de mapas: la puerta CRB y el crecimiento GHSOM permiten analizar cómo se expande la topología ante nuevos datos.
- Docencia y divulgación: el código, estructurado por módulos con docstrings matemáticos, resulta útil para explicar mecanismos de Kohonen, difusión y optimización bayesiana en un mismo repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; las fuentes congeladas son pequeñas (0,5B en int4 y 1B en AWQ grupo 32), por lo que el peso de los pesos base es reducido, pero el sistema añade estructuras GHSOM, Tree-GNN y difusión cuyo consumo no se documenta.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: probablemente sí por el tamaño de las fuentes, pero no confirmado en la información proporcionada.
- Opciones de despliegue: el repositorio se ejecuta con `python3 run_all.py` y `pip install -r requirements.txt`; las fuentes se cargan como ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el pipeline completo declara un presupuesto de aproximadamente una hora.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HAKO-v1 | no disponible (fuentes de 0,5B y 1B congeladas) | no disponible | Híbrido Kohonen + MoE + GNN + difusión | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-0.5B | 0,5B | 32K (según versión estándar) | Transformer denso | Apache 2.0 (versión estándar) | Amplia |
| Granite-4.0-1B | 1B | no disponible | Transformer denso | Apache 2.0 (versión estándar) | Amplia |

La comparación es limitada porque HAKO-v1 no es un modelo base entrenado, sino un orquestador sobre fuentes congeladas; no compite en la misma categoría de evaluación que los transformers densos.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia pública de rendimiento en tareas estándar.
- Licencia no especificada: impide determinar si el uso comercial es posible; además, las licencias de las fuentes subyacentes (Qwen2.5 y Granite) deben respetarse por separado.
- Idiomas no documentados: no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación: las fuentes congeladas son de tamaño reducido (0,5B y 1B), lo que incrementa la probabilidad de respuestas incorrectas o incoherentes.
- Complejidad operativa: el pipeline requiere variables de entorno, presupuesto de tiempo y múltiples fases; no es un modelo listo para producción.
- Madurez: cero descargas y cero likes en el momento de la consulta, sin comunidad que valide los resultados.
- Dependencia de las fuentes: cualquier limitación de Qwen2.5-0.5B y granite-4.0-1b se hereda en la generación.
- Afirmaciones matemáticas no revisadas por pares: las demostraciones residen en docstrings y tests propios, sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/PowerMachine/HAKO-v1
