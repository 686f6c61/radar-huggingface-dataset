# ShaddockNH3/mediguard-mini-2b-sft

## Resumen

MediGuard-Mini (Qwen3.5-2B SFT) es un modelo de lenguaje especializado en triaje médico previo a la consulta para chino, desarrollado por ShaddockNH3. Sobre el modelo base Qwen/Qwen3.5-2B se aplicó un ajuste fino con LoRA nativo en BF16 durante una época, con el objetivo de identificar derivaciones a especialidad incorrecta entre 12 departamentos y emitir salidas JSON conformes a un esquema fijo. El modelo está pensado como una barrera ligera previa a la consulta, capaz de ejecutarse en entornos con poca VRAM.

Con 1.881.825.088 parámetros de pesos completos y un tamaño de repositorio de 3,8 GB, el modelo prioriza la eficiencia: según la model card, alcanza una latencia P50 de unos 527 ms y puede ejecutarse en cuantización de 4 bits ocupando aproximadamente 1,5 GB. Su relevancia actual reside en el nicho de la preconsulta médica en chino con restricciones de memoria y en la generación de JSON estrictamente estructurado.

No obstante, el propio autor advierte de una limitación crítica: la recuperación real de casos urgentes (etiqueta RED) en lenguaje oral espontáneo es de solo 3/10 en el conjunto congelado `guard_gold_180`, por lo que el modelo no debe usarse aisladamente como barrera de triaje de emergencias y requiere reglas duras L1 y una revisión en la nube L3 en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (`qwen3_5_text`), ajuste fino LoRA sobre Qwen/Qwen3.5-2B |
| Parametros totales | 1.881.825.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (mencionado en la model card como opcion de ~1,5 GB); otros no disponibles |
| Idiomas soportados | Chino (zh) |
| Licencia | MIT |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de texto de 2B parámetros aproximadamente, y se especializa mediante un ajuste fino con LoRA nativo en BF16 durante una época, cuyo resultado se fusiona y exporta. El objetivo del ajuste es doble: la clasificación de errores de derivación entre 12 especialidades médicas y la generación de salidas JSON conformes a un esquema predefinido.

La model card no detalla la composición del conjunto de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas adicionales como RLHF o DPO; estos datos no están disponibles. La única información sobre entrenamiento disponible es la técnica LoRA y su duración (1 época). El autor advierte que la distribución del corpus real está sesgada, lo que afecta directamente a la recuperación de casos urgentes.

## Capacidades

- Generación de texto en chino orientada a preconsulta médica.
- Identificación de derivación incorrecta entre 12 especialidades (错科识别).
- Salida JSON estructurada conforme a un esquema (100,0 % de conformidad en los conjuntos evaluados).
- Capacidad de razonamiento limitada al dominio de triaje y estructuración.
- No se documenta soporte de tool calling, function calling ni uso como agente multietapa.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al chino según los metadatos (idioma `zh`).

## Casos de uso

- Pretriaje en centros de salud con hardware limitado: el modelo puede clasificar la especialidad adecuada y detectar derivaciones erróneas en un flujo de preconsulta ejecutándose en GPU de consumo con cuantización de 4 bits (~1,5 GB) y latencia P50 de ~527 ms.
- Generación de JSON estructurado para sistemas de historia clínica: al garantizar 100,0 % de conformidad en los conjuntos evaluados, puede integrarse como generador de registros previos a la consulta consumidos por un backend.
- Filtro de primera etapa en pipelines de triaje: situado tras reglas duras L1 y antes de una revisión L3 en la nube, puede reducir el tráfico hacia modelos mayores para casos no urgentes, dado su coste computacional bajo.
- Evaluación de calidad de derivaciones en auditorías: permite marcar automáticamente casos donde la especialidad asignada no coincide con la sugerida por el modelo, con una exactitud de especialidad del 93,9 %–94,2 % en los conjuntos de evaluación.
- Prototipado e investigación en NLP clínico en chino: el modelo sirve como línea base ligera para experimentos de clasificación y estructuración en entornos académicos con recursos limitados.
- Despliegue en entornos de borde: su tamaño y latencia permiten ejecutarlo en dispositivos con poca VRAM, útil para demostraciones de preconsulta offline, siempre acompañado de las salvaguardas recomendadas.

## Benchmarks y rendimiento

| Conjunto | Schema | Recall urgente (RED) | Falsos positivos RED en normales | Exactitud de especialidad | F1 de derivación errónea | Conformidad JSON |
|---|---|---|---|---|---|---|
| `guard_gold_180` (RED=42) | 100,0 % | 81,0 % (34/42) | 0,8 % | 93,9 % | 94,7 % | 100,0 % |
| `holdout_blind` (120, sin RED) | 100,0 % | No aplica | 3,5 % | 94,2 % | 92,1 % | 100,0 % |

Además, la model card indica que en lenguaje oral espontáneo real la recuperación RED es de 3/10 dentro de `guard_gold_180`. No se publican resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GB en cuantización de 4 bits según la model card; en BF16 se estima en torno a 4 GB (cálculo derivado de 1,88 mil millones de parámetros).
- GPU recomendadas: no se especifican GPU concretas en la información disponible; por tamaño y cuantización, cabe en GPU de consumo con 6–8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060 o RTX 4090) en 4 bits.
- Opciones de despliegue: no se documentan explícitamente; los formatos safetensors y la etiqueta `qwen3_5_text` sugieren compatibilidad con librerías estándar de transformers, aunque vLLM, llama.cpp, Ollama o TGI no se mencionan en la model card.
- Latencia: P50 de ~527 ms según el autor; no se documenta throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento específico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MediGuard-Mini (Qwen3.5-2B SFT) | ~1,88 B | No disponible | F1 94,7 % / exactitud 93,9 % en triaje (guard_gold_180) | MIT | Hugging Face |
| Qwen/Qwen3.5-4B (sin fine-tuning) | 4 B (según nombre) | No disponible | Recomendado por el autor para priorizar recall urgente; sin cifras publicadas | No disponible en la información proporcionada | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~1,88 B | No disponible | Sin resultados médicos publicados en la información disponible | No disponible en la información proporcionada | Hugging Face |

No se dispone de más datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- Recuperación de casos urgentes insuficiente: 3/10 en lenguaje oral real dentro de `guard_gold_180`; no debe utilizarse en solitario como barrera de emergencias.
- La model card exige combinar el modelo con reglas duras L1 y revisión en la nube L3 en producción.
- Sesgo de dominio: el autor señala que la distribución del corpus real está sesgada y afecta al rendimiento en casos urgentes.
- Falsos positivos RED del 0,8 % en `guard_gold_180` y del 3,5 % en `holdout_blind`, lo que puede generar alertas innecesarias.
- Soporte limitado al chino; no se documentan otros idiomas.
- Riesgo de alucinación en salidas textuales no estructuradas, aunque la conformidad JSON es del 100,0 % en los conjuntos evaluados.
- Licencia MIT, permisiva para uso comercial, pero el autor declara que el modelo es solo para investigación en ingeniería y referencia de triaje previo, no para diagnóstico médico ni recomendaciones de prescripción.
- Sin datos publicados sobre longitud de contexto, datos de entrenamiento ni soporte de herramientas; la integración en agentes debe validarse manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShaddockNH3/mediguard-mini-2b-sft
- Repositorio y protocolo de evaluación: https://github.com/ShaddockNH3/MediGuard-Mini
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Alternativa recomendada por el autor para priorizar recall urgente: https://huggingface.co/Qwen/Qwen3.5-4B
