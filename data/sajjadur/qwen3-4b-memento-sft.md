# Sajjadur/Qwen3-4B-Memento-SFT

## Resumen

Qwen3-4B-Memento-SFT es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario Sajjadur para la competición White Circle Halo (pista de post-entrenamiento ft-hf). Su objetivo es dotar a un modelo de 4B parámetros de una memoria a largo plazo gestionable mediante cinco herramientas: `memory_save`, `memory_update`, `memory_forget`, `memory_search` y `profile_write`. Es la etapa supervisada de Qwen3-4B-Memento, que añade 75 pasos de GRPO sobre este checkpoint.

El modelo se entrenó con LoRA SFT sobre 12.860 filas del dataset Sajjadur/memento-train, combinando trayectorias de profesores (gpt-oss-120b y Mistral Large 3) con filas de autodestilación para preservar capacidades generales. Sobre el conjunto de test de Sajjadur/convomem-memops, mejora el MemScore juzgado de 39,6 (base) a 71,4, con una corrección de acciones del 84,4 %.

Es relevante porque demuestra que un modelo pequeño (4B) puede gestionar memoria persistente mediante tool calling de forma estructurada, aunque depende fuertemente del harness y del prompt de sistema con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración de servicio recomendada con vLLM) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 y se ajusta mediante LoRA SFT con el toolkit Halo (White Circle). El entrenamiento usa 12.860 filas del dataset Sajjadur/memento-train (configuración `sft-v3`), distribuidas en 8.104 filas de trayectorias generadas por gpt-oss-120b (Nebius Token Factory), 2.934 filas de trayectorias de Mistral Large 3 (Mistral API) y 1.822 filas de autodestilación general (instrucciones estilo IFEval y entrenamiento de GSM8K) para preservar las capacidades del modelo base. Los adaptadores LoRA se fusionaron en los pesos base.

La especialización consiste en aprender a invocar las cinco herramientas de memoria (`memory_save`, `memory_update`, `memory_forget`, `memory_search`, `profile_write`) dentro de episodios conversacionales. El modelo requiere el harness, la búsqueda de memoria y el prompt de sistema con los que fue entrenado, disponibles en la carpeta `memory-agent/` de la entrega de la competición. No se documenta una innovación arquitectónica propia más allá del ajuste por SFT sobre el modelo base.

## Capacidades

- Generación de texto conversacional en inglés.
- Gestión de memoria a largo plazo mediante cinco herramientas: guardar, actualizar, olvidar, buscar y escribir perfil.
- Tool calling / function calling compatible con el parser `hermes` de vLLM.
- Razonamiento multi-paso dentro de episodios de memoria (búsqueda, recuperación y actualización).
- Capacidades generales preservadas parcialmente del modelo base (IFEval baja 1,3 puntos respecto al base).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes conversacionales con memoria persistente: el modelo puede guardar y recuperar preferencias del usuario entre sesiones mediante `memory_save` y `memory_search`, usando la ventana de 32.768 tokens para mantener el contexto del episodio.
- Agentes de atención al cliente con historial: permite registrar incidencias y datos de perfil con `profile_write` y consultarlos en turnos posteriores, aunque las actualizaciones y olvidos son sus acciones más débiles.
- Sistemas de recomendación personalizada: el perfil de usuario acumulado mediante `profile_write` sirve como contexto para sugerencias en conversaciones sucesivas.
- Investigación sobre memoria en LLM: el modelo y sus datasets (convomem-memops, memento-external-evals) permiten reproducir experimentos de MemScore y comparar con el modelo base.
- Pipelines de agentes con tool calling en vLLM: se despliega con `--enable-auto-tool-choice --tool-call-parser hermes` para integrarse en flujos de agentes que requieran memoria estructurada.
- Evaluación de estrategias de actualización y olvido: útil para estudiar por qué el 39 % de las actualizaciones dejan valores antiguos en notas secundarias y el 28 % de los olvidos no eliminan el valor de todas las notas.
- Prototipos de asistente personal en inglés: con la demo en vivo (memento-agent.lovable.app) como referencia de integración.

## Benchmarks y rendimiento

Test split de Sajjadur/convomem-memops: 300 episodios, herramientas de memoria finales y prompt de sistema, temperatura 0, media ± desviación estándar sobre 3 semillas.

| Modelo | MemScore juzgado | MemScore solo código | Corrección de acciones |
|---|---:|---:|---:|
| Qwen3-4B-Memento (este modelo + GRPO) | 72,4 ± 0,2 | 78,3 ± 0,3 | 84,7 ± 0,5 |
| Qwen3-4B-Memento-SFT | 71,4 ± 0,4 | 77,6 ± 0,3 | 84,4 ± 0,2 |
| Qwen3-4B-Instruct-2507 (base) | 39,6 ± 0,4 | 42,6 ± 0,3 | 60,7 ± 0,5 |

IFEval empeora 1,3 puntos respecto al modelo base. En conjuntos externos las ganancias son menores: en Qwen3-4B-Memento, LongMemEval-100 obtiene 38,0 frente a 22,0 del base.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio ocupa 8,1 GB; el recuento de parámetros no está verificado y no se debe inferir VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Despliegue: vLLM con el chat template del repositorio (`vllm serve Sajjadur/Qwen3-4B-Memento-SFT --enable-auto-tool-choice --tool-call-parser hermes --max-model-len 32768`). También es compatible con text-generation-inference y endpoints según los tags.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MemScore juzgado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Memento-SFT | 4B (no verificado) | 32.768 (config. vLLM) | 71,4 ± 0,4 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Memento (SFT + GRPO) | 4B (no verificado) | 32.768 (config. vLLM) | 72,4 ± 0,2 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B (no verificado) | no disponible | 39,6 ± 0,4 | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de memoria a largo plazo en la información proporcionada.

## Limitaciones y advertencias

- El harness importa: fue entrenado y evaluado con una búsqueda de memoria y un prompt de sistema concretos (carpeta `memory-agent/`); otras herramientas o prompts no están probadas.
- Las actualizaciones y olvidos son sus acciones más débiles: aproximadamente el 61 % de las actualizaciones dejan un único valor vigente (el resto conserva el valor antiguo en una segunda nota) y el 72 % de los olvidos eliminan el valor de todas las notas.
- Los datos de test son basados en plantillas: los episodios son conversaciones de ConvoMem con turnos insertados; frases como "next Friday" pueden ser ambiguas entre fechas de sesión.
- En conjuntos externos las ganancias son menores (LongMemEval-100: 38,0 frente a 22,0 del base en Qwen3-4B-Memento).
- Solo inglés; es un modelo de 4B y comete errores. No debe usarse para memoria en contextos médicos, legales o de seguridad crítica.
- La licencia del modelo es Apache-2.0, pero los datos de entrenamiento se publican bajo CC-BY-NC-4.0 (derivados de ConvoMem), lo que restringe su uso comercial.
- El modelo base Qwen3-4B-Instruct-2507 tiene sus propias limitaciones y sesgos no detallados en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sajjadur/Qwen3-4B-Memento-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Variante con GRPO: https://huggingface.co/Sajjadur/Qwen3-4B-Memento
- Dataset de entrenamiento: https://huggingface.co/datasets/Sajjadur/memento-train
- Dataset de evaluación (MemScore): https://huggingface.co/datasets/Sajjadur/convomem-memops
- Evaluaciones externas: https://huggingface.co/datasets/Sajjadur/memento-external-evals
- Trayectorias del agente: https://huggingface.co/datasets/Sajjadur/Qwen3-4B-Memento-trajectories
- Writeup en Hugging Face Spaces: https://huggingface.co/spaces/Sajjadur/Qwen3-4B-Memento
- Demo en vivo: https://memento-agent.lovable.app/
- Competición White Circle Halo: https://github.com/whitecircle/halo/tree/competition
- Toolkit Halo: https://github.com/whitecircle/halo
- Paper de ConvoMem: https://arxiv.org/abs/2511.10523
