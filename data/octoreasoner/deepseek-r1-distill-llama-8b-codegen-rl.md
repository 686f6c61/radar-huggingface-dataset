# OctoReasoner/DeepSeek-R1-Distill-Llama-8B-CodeGen-RL

## Resumen
DeepSeek-R1-Distill-Llama-8B-CodeGen-RL es un ajuste fino del modelo destilado DeepSeek-R1-Distill-Llama-8B, desarrollado por el usuario OctoReasoner y publicado en Hugging Face. El modelo parte de la base Llama-3.1-8B de Meta sobre la que DeepSeek destiló su conocimiento de razonamiento, y aplica un entrenamiento adicional con refuerzo (RL) orientado a generación y razonamiento sobre código. Resuelve el problema de obtener un modelo compacto (~8.000 millones de parámetros) capaz de razonar en tareas de programación sin requerir infraestructura de modelos abiertos de mayor tamaño.

Se trata de un ajuste experimental de la comunidad, no de un lanzamiento oficial de DeepSeek, con licencia MIT y acceso restringido (gated) en el Hub. Por su tamaño y su enfoque en código y razonamiento, resulta relevante para desarrolladores que necesitan un modelo local de código con presupuesto de VRAM limitado. La arquitectura subyacente es un transformer denso de la familia Llama, con 8.030.261.248 parámetros de pesos completos según los metadatos del Hub y un repositorio de 16,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama, base DeepSeek-R1-Distill-Llama-8B) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; cuantizaciones posteriores no documentadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura transformer densa de Llama-3.1-8B, tal como fue destilada por DeepSeek en DeepSeek-R1-Distill-Llama-8B a partir del modelo de razonamiento DeepSeek-R1. Sobre esa base, OctoReasoner ha aplicado un ajuste fino con aprendizaje por refuerzo (RL) orientado a generación y razonamiento de código, según indican las etiquetas del repositorio (reinforcement-learning, verl) y el dataset referenciado OctoReasoner/FinalMix3.

La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni los algoritmos concretos de RL más allá de la referencia a la librería verl. Tampoco se documenta si hubo fases de SFT, DPO o RLHF adicionales. El ajuste mantiene el formato conversacional del modelo base y está especializado en inglés.

## Capacidades
- Generación de texto y razonamiento en inglés.
- Generación de código y razonamiento sobre código (code-generation, code-reasoning).
- Razonamiento por pasos fomentado por el ajuste de RL en tareas de programación.
- Formato conversacional (chat) heredado del modelo base destilado.
- Compatible con pipelines de transformers y text-generation-inference.
- Compatible con endpoints estándar del Hub (endpoints_compatible).
- Idiomas adicionales distintos del inglés: no disponible.

## Casos de uso
- Asistencia de programación local: el modelo puede integrarse en editores (estilo extensión de VS Code) para sugerir código y explicar soluciones paso a paso con 8.030 millones de parámetros, desplegable en una GPU de gama alta de consumo.
- Generación de fragmentos de código en pipelines de CI: su compatibilidad con el stack de transformers e inference permite automatizar tareas de generación de tests o plantillas dentro de flujos de integración continua.
- Resolución de ejercicios de programación con razonamiento: el ajuste de RL orientado a code-reasoning lo hace adecuado para prototipos que generen código a partir de enunciados en inglés.
- Prototipado de agentes de código: su formato conversacional permite encadenar conversaciones multi-turno en flujos de asistencia técnica sobre repositorios pequeños.
- Evaluación comparativa de destilaciones: sirve como referencia para investigadores que comparan técnicas de RL (verl) frente a SFT sobre modelos destilados de razonamiento.
- Despliegue en entornos con requisitos de licencia permisiva: al distribuirse bajo MIT, puede incorporarse a productos propietarios sin restricciones copyleft, siempre respetando la política de acceso gated del Hub.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada en precisión completa (FP16/BF16): en torno a 16 GB de pesos, requiriendo aproximadamente 18-20 GB de VRAM con overhead de activaciones para inferencia en batch pequeño.
- Cuantización a 8 bits: aproximadamente 8 GB de VRAM, apto para GPU como RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Cuantización a 4 bits: aproximadamente 5-6 GB de VRAM, apto para GPU de gama de consumo como RTX 4080, RTX 4070 Ti o RTX 3080 (12 GB) con margen limitado.
- GPU recomendadas para uso sin cuantizar: A100 40/80 GB, H100 SXM de 80 GB, L40S; en consumo: RTX 4090 o RTX 3090.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (TGI), y por la arquitectura Llama, técnicas estándar como vLLM y llama.cpp sin garantía explícita del autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OctoReasoner/DeepSeek-R1-Distill-Llama-8B-CodeGen-RL | 8.030 M | no disponible | Codigo y razonamiento (RL) | MIT | Gated en HF |
| deepseek-ai/DeepSeek-R1-Distill-Llama-8B (base) | 8.030 M | no disponible | Razonamiento general | MIT | Publico |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | no disponible | no disponible | Razonamiento general | MIT | Publico |

No se dispone de datos de rendimiento comparativo publilados en la información disponible para valorar mejoras del ajuste respecto a su base.

## Limitaciones y advertencias
- Modelo experimental de la comunidad: sin benchmarks publicados ni evaluación formal de calidad.
- Entrenado principalmente en inglés; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación y de código incorrecto en tareas fuera de su dominio de entrenamiento.
- La longitud de contexto no está documentada; no debe asumirse un valor mayor que el del modelo base sin verificación empírica.
- Licencia MIT: permite uso comercial, pero el acceso en el Hub es gated (requiere aceptar condiciones del autor).
- La referencia a dataset propio (FinalMix3) sin documentación pública dificulta auditar la composición y posibles sesgos del entrenamiento.
- No se documentan capacidades de tool calling, agentes o visión.

## Enlaces
- Hugging Face: https://huggingface.co/OctoReasoner/DeepSeek-R1-Distill-Llama-8B-CodeGen-RL
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-8B
- Dataset referenciado: https://huggingface.co/datasets/OctoReasoner/FinalMix3
- Librería de RL referenciada (verl): https://github.com/volcengine/verl
