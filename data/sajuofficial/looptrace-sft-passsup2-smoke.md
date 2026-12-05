# sajuofficial/looptrace-sft-passsup2-smoke

## Resumen

looptrace-sft-sft-passsup2-smoke es un adaptador PEFT (LoRA) entrenado sobre el modelo base `thinkingmachines/TML-d24-varloop-research`. Lo publica el usuario sajuofficial como artefacto de una competición denominada "White Circle Halo Competition" (track ft-inkling, "Depth on demand"), centrada en el trazado de código sin cadena de pensamiento (no-CoT code tracing). El adaptador se ha ajustado mediante SFT (supervised fine-tuning) para que el modelo base ejecute tareas de seguimiento de ejecución de código sin generar razonamiento explícito intermedio.

El modelo es relevante únicamente como pieza de investigación y como ejemplo de fine-tuning ligero sobre un backbone experimental. No hay información pública sobre arquitectura, tamaño, contexto, licencia o idiomas del modelo base ni del adaptador. El nombre incluye el sufijo "smoke", lo que sugiere una ejecución de prueba o de validación más que un artefacto destinado a producción.

La ficha se limita a documentar lo que consta en la model card y en los metadatos de Hugging Face; cualquier dato no presente se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador PEFT/LoRA sobre `thinkingmachines/TML-d24-varloop-research`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (libreria declarada: `peft`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT (probablemente LoRA, dado el tag `peft`) que se aplica sobre el modelo base `thinkingmachines/TML-d24-varloop-research`. No se especifican en la model card el rango del adaptador, los módulos objetivo, el número de parámetros entrenables, la composición del dataset de SFT ni el número de tokens de entrenamiento. Tampoco se detalla si hubo RLHF, DPO u otras etapas de alineación posteriores al SFT.

El objetivo declarado del entrenamiento es el "no-CoT code tracing": el modelo debe trazar la ejecución de código sin emitir cadena de pensamiento explícita. La nomenclatura "varloop" del modelo base sugiere variantes de bucles, pero no se aporta documentación técnica al respecto. El sufijo "smoke" indica que se trata de una ejecución de prueba, no de un entrenamiento completo validado.

## Capacidades

- Trazado de ejecución de código sin cadena de pensamiento explícita (objetivo declarado del fine-tuning).
- Generación de texto y razonamiento: no disponible de forma específica para este adaptador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en razonamiento sin CoT: el adaptador sirve para estudiar cómo se comporta un modelo ajustado para trazar código sin emitir pasos intermedios, en el contexto de la competición "Depth on demand".
- Evaluación de técnicas de SFT ligero: útil como referencia para comparar adaptadores LoRA sobre el mismo backbone en tareas de code tracing.
- Reproducción de experimentos de la competición: permite replicar el pipeline de fine-tuning descrito en el writeup enlazado.
- Análisis de robustez en trazado de bucles: dado el nombre "varloop" del modelo base, puede emplearse para estudiar el seguimiento de bucles de longitud variable.
- Docencia e investigación académica: como ejemplo práctico de adaptador PEFT publicado junto a su writeup.
- Prototipado interno: únicamente en entornos controlados, dado que no hay datos de rendimiento ni licencia clara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamaño del modelo base, no documentado).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con `transformers` y `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen adaptadores públicos comparables sobre el mismo modelo base ni alternativas documentadas en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial ni redistribución.
- El sufijo "smoke" indica una ejecución de prueba; no hay garantías de calidad del ajuste.
- No hay información sobre sesgos, alucinación o limitaciones de idioma.
- El modelo base es de investigación (`thinkingmachines/TML-d24-varloop-research`); su disponibilidad y condiciones pueden cambiar.
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.
- No apto para producción sin evaluación previa y sin aclaración de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/sajuofficial/looptrace-sft-passsup2-smoke
- Writeup de la competición: https://huggingface.co/spaces/sajuofficial/looptrace-writeup
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
