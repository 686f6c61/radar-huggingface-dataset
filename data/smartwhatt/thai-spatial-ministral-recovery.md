# SmartWhatt/thai-spatial-ministral-recovery

## Resumen

`SmartWhatt/thai-spatial-ministral-recovery` es un artefacto de investigación publicado en Hugging Face, no un modelo entrenado listo para usar. Se trata del "brazo de recuperación" (recovery arm) del track ft-mistral de la White Circle Halo Competition, un experimento de ajuste fino con LoRA y GRPO offline sobre el modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16`, orientado a razonamiento espacial en tailandés y tareas image-text-to-text.

El repositorio no contiene pesos de adaptador. El autor entrenó cuatro checkpoints LoRA (30, 60, 90 y 120 pasos) con una receta conservadora (LR 2e-7, `kl_beta` 0.02, 120 grupos filtrados no degenerados) y una regla de selección pre-registrada: elegir el checkpoint más temprano que no quedase por debajo del modelo base intacto en una selección limpia de 60 filas. Ningún checkpoint alcanzó ese umbral, por lo que el proceso se detuvo por diseño y los pesos, que residían solo en el contenedor de ejecución, se perdieron.

Su relevancia es metodológica: documenta un resultado negativo auditable sobre mitigación de deriva de formato en ajuste fino con RL, y demuestra que una receta conservadora puede preservar el contrato de respuesta del modelo base sin aportar ganancias de precisión. Es útil para investigadores que diseñan pipelines de GRPO offline y reglas de early stopping sensibles al formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Mistral (modelo base Ministral 3 8B Instruct) |
| Parametros totales | no disponible (los pesos del adaptador no se publican) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tailandés (según tags); resto no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio no contiene pesos; solo YAML, JSON y JSONL) |

## Arquitectura y entrenamiento

El objeto de estudio es un adaptador LoRA entrenado con PEFT sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer decoder-only de la familia Mistral en precisión BF16. El pipeline declarado es image-text-to-text, aunque la model card no detalla la torre de visión ni la integración multimodal del base.

El entrenamiento siguió un esquema de GRPO offline: se reutilizaron rollouts cacheados de la ronda 1, filtrados a 120 grupos no degenerados (68 fotos reales y 52 renderizadas, mezcla con predominio de datos reales). Se aplicó LR 2e-7 durante 120 pasos con `kl_beta` 0.02 frente al base con adaptadores desactivados, generando checkpoints en los pasos 30, 60, 90 y 120. La innovación metodológica es la regla de selección pre-registrada con criterio de formato: el checkpoint más temprano que no cayese por debajo del base intacto en una selección limpia de 60 filas (primeros 30 ids de manifiesto fijo por fuente, decodificación greedy). Al no cumplirse, el driver se detuvo sin seleccionar checkpoint.

## Capacidades

- El repositorio no publica un modelo funcional: no hay pesos de adaptador, por lo que no es desplegable.
- El modelo base subyacente (Ministral 3 8B Instruct) soporta generación de texto e image-text-to-text, pero las capacidades concretas no se detallan en la información disponible.
- El experimento se centra en razonamiento espacial (spatial reasoning) en tailandés, según los tags.
- No se documenta soporte de tool calling, function calling, agentes ni modos de razonamiento extendido.
- No se documentan capacidades multilingües más allá del tailandés.

## Casos de uso

- Auditoría de experimentos de RL: el repositorio conserva `recovery_config.yaml`, `selection.json`, predicciones por checkpoint y métricas, lo que permite reproducir y verificar la decisión de selección de un pipeline de GRPO offline.
- Diseño de reglas de early stopping sensibles al formato: las métricas estrictas y semánticas por checkpoint sirven como referencia para definir criterios que detecten deriva de formato en ajuste fino.
- Investigación sobre mitigación de deriva: el par base vs. adaptador de ronda 1 (0.5167 frente a 0.2833 en strict overall) cuantifica la magnitud del problema y el efecto de una receta conservadora.
- Estudio de mezclas de datos real/sintético: la selección de 120 grupos (68 reales, 52 renderizados) documenta cómo se construyó una mezcla con predominio de datos reales para un dominio específico.
- Reproducibilidad de resultados negativos: `ancestry.json` registra job id, receta y motivo de ausencia de pesos, útil como plantilla de trazabilidad en publicaciones de investigación.
- Formación y revisión por pares: el artefacto ejemplifica cómo documentar un resultado negativo de forma auditable sin publicar pesos.

## Benchmarks y rendimiento

Resultados sobre la selección pre-registrada de 60 filas (decodificación greedy):

| Candidato | Strict overall | Strict real | Strict rendered | Semantic overall |
|---|---:|---:|---:|---:|
| Base intacto | 0.5167 | 0.5667 | 0.4667 | 0.5167 |
| Adaptador de deriva ronda 1 | 0.2833 | 0.2000 | 0.3667 | 0.4000 |
| Recovery checkpoint-30 | 0.5000 | 0.5667 | 0.4333 | 0.5000 |
| Recovery checkpoint-60 | 0.4833 | 0.5333 | 0.4333 | 0.4833 |
| Recovery checkpoint-90 | 0.5000 | 0.5333 | 0.4667 | 0.5000 |
| Recovery checkpoint-120 | 0.5000 | 0.5333 | 0.4667 | 0.5000 |

Comparación pareada base vs. checkpoint-120 en las 60 filas: 30 aciertos en ambos, 1 solo del base, 0 solo del checkpoint entrenado y 29 fallos en ambos. El autor advierte que una diferencia inferior a ~0.08 está dentro del ruido de esta comparación de una sola pasada y muestra pequeña.

## Requisitos de hardware

- No aplica para este repositorio: no contiene pesos desplegables.
- Para el modelo base `Ministral-3-8B-Instruct-2512-BF16`, la VRAM estimada sería de aproximadamente 16 GB en BF16, pero este dato no se proporciona en la información disponible.
- GPU recomendadas, opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) y latencia/throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| thai-spatial-ministral-recovery | no disponible (sin pesos) | no disponible | no disponible | Solo artefactos de evidencia |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (base) | 8B (según nombre) | no disponible | no disponible | Pesos publicados en HF |
| Otros adaptadores LoRA de razonamiento espacial en tailandés | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Los pesos del adaptador no están en el repositorio; solo se conserva la evidencia de la decisión de selección.
- La comparación sobre 60 filas es de una sola pasada y muestra pequeña; diferencias por debajo de ~0.08 caen dentro del ruido.
- Ningún checkpoint de recuperación superó al base; la única afirmación sostenida es negativa.
- No se probó una recuperación con LR más alto sobre la misma mezcla filtrada; queda como experimento pendiente.
- Licencia no disponible: no puede asumirse uso comercial.
- Idiomas y cobertura más allá del tailandés no están documentados.
- Riesgo de alucinación y sesgos del modelo base no evaluados en la información disponible.
- Al no haber pesos, no es apto para producción ni para inferencia directa.

## Enlaces

- Hugging Face: https://huggingface.co/SmartWhatt/thai-spatial-ministral-recovery
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- White Circle Halo Competition: no disponible (no se proporciona URL)
- Paper, blog o demo adicionales: no disponibles
