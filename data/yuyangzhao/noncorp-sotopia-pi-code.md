# YuyangZhao/NonCorp-SOTOPIA-Pi-Code

## Resumen

NonCorp-SOTOPIA-Pi-Code es un repositorio de código publicado por el usuario YuyangZhao que contiene la reproducción (baseline) del método SOTOPIA-π (Wang et al., ACL 2024, arXiv 2403.08715) aplicado a un agente comprador en negociación simulada. El repositorio no incluye pesos de modelo, partidas ni ejemplos de entrenamiento: únicamente scripts para recolectar partidas del profesor, filtrarlas con la regla de behavior cloning (BC) del artículo original y lanzar un ajuste fino supervisado (SFT) con todos los parámetros sobre Qwen3.5-4B.

El pipeline descrito entrena un agente comprador contra un vendedor-persona congelado implementado con Qwen3.5-27B. El profesor fue deepseek-v4.1-flash con modo think desactivado: jugó 100 tareas de entrenamiento contra 10 personas vendedoras (1.000 partidas), de las que el filtro BC conservó 591 partidas y generó 2.239 ejemplos (uno por turno del comprador). El ajuste se hizo hasta 20 épocas con FSDP2, seleccionando el checkpoint por recompensa de validación (paso 170, época 5).

Es relevante porque ejemplifica un flujo completo y reproducible de aprendizaje por imitación para agentes sociales conversacionales de negociación, apoyado en la biblioteca `stom` (paquete del juego) y en scripts de evaluación contra vendedores locales y vía API.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B, modelo base ajustado por SFT) |
| Parámetros totales | 4B (modelo base Qwen3.5-4B; no disponible confirmación adicional) |
| Parámetros activos | No aplica (no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | No contiene pesos; solo código (el SFT produce un checkpoint de Qwen3.5-4B ajustado) |

## Arquitectura y entrenamiento

El repositorio implementa el método SOTOPIA-π, que mejora un agente mediante ajuste fino supervisado en solitario (sin refuerzo por recompensa en línea). La fase `collect` de `baselines/sotopia_pi.py` juega el profesor (deepseek-v4.1-flash, think off) contra el vendedor-persona congelado (Qwen3.5-27B) en 100 tareas × 10 personas = 1.000 partidas. La fase `filter` aplica la regla BC del artículo: conserva las dos mejores partidas por tarea y, además, partidas clasificadas entre la 3.ª y la 10.ª cuando su recompensa supera el menor entre la media de la tarea y la media global. Resultado: 591 partidas y 2.239 ejemplos (uno por turno del comprador).

El ajuste (`train/sft.py`) es full-parameter con FSDP2, hasta 20 épocas, batch de 64 ejemplos, learning rate 1e-5 con warmup del 5% y decaimiento coseno; la pérdida cubre únicamente los tokens de respuesta. El checkpoint se elige sobre escenarios de validación frente a Qwen3.5-27B; el paso 170 (época 5) obtiene la mayor recompensa de validación y se evalúa una sola vez en test. El docstring de `baselines/sotopia_pi.py` detalla qué sigue el artículo original y qué propia del juego de este proyecto.

## Capacidades

- Generación de texto conversacional para negociación en dominios de comercio simulados (tareas tipo SOTOPIA).
- Behavior cloning (imitación) de un profesor de mayor calidad conversacional.
- Juego multi-turno como agente comprador contra vendedores-persona.
- Integración con scripts de colecta, filtrado, entrenamiento y evaluación (local y vía API).
- Evaluación reproducible contra vendedores locales (Qwen3.5-27B) y vía API (GLM-5.3, gpt-6.2-sol).
- Capacidades de razonamiento y tool calling no documentadas en esta información.

## Casos de uso

- Investigación en agentes sociales de negociación: el repositorio permite reproducir el pipeline BC de SOTOPIA-π sobre un agente comprador y evaluar su recompensa frente a personas vendedoras.
- Entrenamiento de agentes compradores para comercio electrónico simulado: usar `collect` con un profesor de alta calidad y `filter` con la regla BC para construir un dataset de turnos de comprador.
- Benchmark de compradores alternativos: los scripts `run/sotopia_eval.sh` y `run/sotopia_eval_v2.sh` seleccionan checkpoints y comparan contra vendedores locales y API.
- Experimentos de ajuste fino reproducible en infraestructura de un nodo: `train/sft.py` con FSDP2 permite lanzar SFT full-parameter sobre Qwen3.5-4B con el script `run/sotopia_train.sh`.
- Estudio de tolerancia a vendedores adversarios: `run/sotopia_glm53.sh` y `run/run_sotopia_gpt62sol.sh` evalúan el comprador entrenado frente a vendedores API distintos de Qwen3.5-27B.
- Base para investigación en agentes multi-paso y negociación con recompensa basada en partida: el pipeline sirve como referencia metodológica, aunque requiere mencionar el código `stom` y `scripts/evaluate.py` (no incluidos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato reportado es la recompensa de validación (el paso 170, época 5, obtuvo la mayor) y una evaluación en test; no se facilitan cifras numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información (depende de la cuantización de Qwen3.5-4B).
- GPU recomendadas: no disponible; los scripts indican números de GPU de las máquinas originales, no un requisito documentado.
- Cabe en GPU de consumidor: probablemente en GPU consumer con cuantización (no confirmado en esta información).
- Opciones de despliegue documentadas: el proyecto usa FSDP2 para entrenamiento, llama al vendedor vía API y `stom`/`scripts/evaluate.py` para evaluación; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| NonCorp-SOTOPIA-Pi-Code | 4B (base ajustado) | BC + SFT para comprador en negociación | Apache-2.0 | Código público en HF |
| SOTOPIA-π (Wang et al., ACL 2024) | No disponible | BC/SR sobre agentes sociales | No disponible | Paper + código original |
| Qwen3.5-4B (modelo base) | 4B | LLM generalista | No disponible | No disponible |
| Qwen3.5-27B (vendedor-persona) | 27B | LLM generalista usado como oponente | No disponible | No disponible |

## Limitaciones y advertencias

- No incluye pesos, partidas ni ejemplos de entrenamiento: solo código; no se puede desplegar directamente como modelo sin entrenar.
- Los scripts requieren el paquete `stom` y `scripts/evaluate.py`, que no están incluidos en el repositorio; sin ellos el código no es ejecutable tal cual.
- Los run scripts conservan rutas y números de GPU de las máquinas originales; requieren adaptación.
- Las API keys se leen de variables de entorno y no aparecen en los ficheros.
- Riesgo de alucinación y sesgos: no documentado en esta información.
- Idiomas soportados: no disponibles; el ajuste se hace sobre Qwen3.5-4B, cuyas capacidades multilingües no se detallan aquí.
- Licencia Apache-2.0 permite uso comercial, pero el modelo ajustado hereda las restricciones que pueda tener su base (no disponibles aquí).
- Solo se reporta evaluación mediante recompensa del juego; no hay benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-SOTOPIA-Pi-Code
- Paper SOTOPIA-π (arXiv): https://arxiv.org/abs/2403.08715
