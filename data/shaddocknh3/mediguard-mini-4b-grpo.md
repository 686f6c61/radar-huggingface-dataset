# ShaddockNH3/mediguard-mini-4b-grpo

## Resumen

MediGuard-Mini es un modelo de lenguaje de 4.205 millones de parámetros derivado de Qwen/Qwen3.5-4B, ajustado mediante GRPO (Group Relative Policy Optimization) por el autor ShaddockNH3. Su propósito es el triaje médico: clasificar la urgencia de una consulta en niveles (GREEN/RED) y asignar la especialidad clínica correspondiente. Está pensado para investigación en ingeniería y como apoyo a la preclasificación de pacientes, no como herramienta de diagnóstico.

El modelo destaca por aplicar GRPO directamente sobre el modelo base sin pasar por una fase de SFT (Supervised Fine-Tuning), con un esquema de recompensas que penaliza con -5.0 los falsos negativos de urgencia crítica (RED). Solo soporta chino (zh) y se distribuye con licencia MIT, con pesos en formato safetensors para el runtime qwen3_5_text.

Es relevante porque propone un enfoque de ajuste por RL puro para un caso de alto riesgo, publicando métricas detalladas de recall de urgencia y precisión de especialidad, algo poco común en modelos de dominio médico de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, runtime qwen3_5_text) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y aplica una fase de GRPO (refuerzo por política con ventaja relativa de grupo) sin SFT previo. El ajuste se realizó durante 100 pasos con `temperature=1.0`, reequilibrando la distribución de etiquetas GREEN/RED del conjunto real hasta una proporción de 1.06:1 y aplicando una penalización neta de -5.0 por omisión de casos RED. El objetivo fueron dos ejes simultáneos: alto recall en urgencias críticas y buena exactitud en la asignación de especialidad.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de refinamiento, y tampoco describe innovaciones técnicas de atención o decodificación más allá del esquema de recompensa. Sí menciona la existencia de reglas duras adicionales de nivel L1 que, aplicadas sobre la salida del modelo, elevan el recall global de urgencias de 59.5% (25/42) a 97.6% (41/42) con 0.0% de falsos positivos en la muestra evaluada.

## Capacidades

- Generación de texto en chino orientada a consultas clínicas.
- Clasificación de urgencia médica en niveles GREEN/RED (triage).
- Asignación de especialidad médica y detección de especialidad incorrecta.
- Salida estructurada conforme a un esquema evaluado (schema 100% en todas las pruebas reportadas).
- Ajuste mediante RL (GRPO) orientado a métricas clínicas de recall/penalización.
- Soporte de tool calling/function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión/audio): no disponible; el modelo es solo texto.
- Soporte multi-turno y de agentes: no disponible en la información proporcionada.

## Casos de uso

- Preclasificación de urgencias en servicios de triaje: el modelo clasifica consultas en GREEN/RED y asigna especialidad, lo que permite priorizar pacientes antes de la intervención humana.
- Filtrado automatizado de bandeja de entrada en hospitales: detectar mensajes con riesgo crítico (RED) para escalarlos de inmediato a un profesional.
- Apoyo a sistemas de derivación de especialidad: usar la predicción de especialidad (exactitud 99.4% en guard_gold_180) para dirigir la consulta al departamento correcto.
- Investigación en RL aplicado a dominio médico: el modelo sirve como referencia reproducible de GRPO sin SFT con penalización severa de falsos negativos.
- Componente en pipelines de preconsulta en plataformas de salud en chino: respuesta estructurada (schema 100%) que se integra con lógica de negocio.
- Evaluación comparativa de métodos de ajuste: su tabla de benchmarks con holdout_blind y val_170 permite contrastar estrategias de recompensa en triaje.

## Benchmarks y rendimiento

Resultados reportados por el autor bajo una 'evaluación -2.5' común (datos de la model card):

| Conjunto | Schema | Recall urgente (sintético / real) | Falsos positivos RED en casos normales | Exactitud de especialidad | F1 de especialidad incorrecta | Reward |
|---|---|---|---|---|---|---|
| guard_gold_180 (RED=42) | 100.0% | 97.6% (32/32 \| 9/10) | 0.0% | 99.4% | 100.0% | 2.3456 |
| holdout_blind (120, sin RED) | 100.0% | N/A | 0.9% | 95.0% | 95.1% | 2.1783 |
| val_170 (RED=22) | 100.0% | 86.4% (12/12 \| 7/10) | 3.9% | 90.0% | 94.7% | 2.0812 |

Con reglas duras L1 superpuestas, el recall de urgencia en guard_gold_180 sube de 59.5% (25/42) a 97.6% (41/42) manteniendo 0.0% de falsos positivos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8.4 GB solo de pesos, más overhead de KV cache y activaciones; no disponible cifra oficial.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, encajaría en GPU de 12–16 GB.
- Cabe en GPU de consumo: probablemente en RTX 3060 12 GB / RTX 4070 / RTX 4090 en bf16; no confirmado por el autor.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de referencia de la misma categoría.

## Limitaciones y advertencias

- Solo idioma chino (zh); no hay datos de rendimiento en otros idiomas.
- No es un sistema de diagnóstico ni prescribe tratamiento; la propia model card lo restringe a investigación en ingeniería y apoyo a preconsulta.
- El rendimiento en casos RED depende en parte de reglas duras L1 externas: sin ellas, el recall cae al 59.5% en guard_gold_180.
- En val_170 el recall de urgencias baja al 86.4%, mostrando variabilidad entre conjuntos.
- Riesgo de alucinación y de falsos positivos no cuantificado fuera de los conjuntos reportados.
- No se documenta longitud de contexto, cuantizaciones ni soporte de tool calling, lo que limita integrarlo en pipelines complejos sin prueba previa.
- Licencia MIT: uso comercial permitido, pero la responsabilidad clínica del uso queda fuera del alcance del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ShaddockNH3/mediguard-mini-4b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
