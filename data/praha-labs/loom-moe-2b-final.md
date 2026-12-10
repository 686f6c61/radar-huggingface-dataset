# Praha-Labs/Loom-MOE-2B-Final

## Resumen

Loom-MOE-2B-Final es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Praha-Labs, derivado de un "upcycling" de Qwen3.5-2B. El modelo se presenta como la etapa final (stage-5, ronda 6) de un pipeline de entrenamiento que incluye GRPO (Group Relative Policy Optimization) sobre los conjuntos E1/E8 con un simulador de usuario, orientado a mejorar el comportamiento agéntico y el tool calling. Cuenta con 2.732.483.008 parámetros totales almacenados en safetensors y un repositorio de 10,9 GB.

La relevancia del modelo radica en su enfoque: parte de una base densa de 2B (Qwen3.5-2B) y la convierte en un MoE mediante upcycling, aplicando después un ajuste con RL (GRPO) específicamente para tareas de function calling y conversaciones multi-turno. El autor reporta métricas de BFCL v4 de 25,3 y 10,3 en multi-turno, lo que sitúa al modelo en un rango modesto pero funcional para agentes ligeros.

No obstante, la información pública es muy limitada: no se especifican idiomas soportados, la licencia es "other" sin texto visible, y no hay pipeline declarado. El modelo parece ser un artefacto de investigación privado con respaldo público, más que un lanzamiento de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen3.5-2B mediante upcycling; tag `qwen3_5_text` |
| Parametros totales | 2.732.483.008 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona evaluación RULER "held", sin cifra) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (texto de licencia no disponible) |
| Formato de pesos | safetensors (formato de exportación HF para plugin vLLM de Loom) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE obtenido por upcycling de Qwen3.5-2B (rama "arm A dl2" según la model card). El checkpoint de origen es `ckpt/s5_final_r6.pt`, que contiene el `state_dict` de `train.py` junto con `route_scale` y los argumentos de entrenamiento; la carpeta de Hugging Face se genera con `serve/export_hf.py` en el formato esperado por el plugin de vLLM de Loom. Esto implica que la arquitectura incluye routing con un factor `route_scale` configurable, típico de los MoE con capa de enrutamiento aprendida.

El entrenamiento de la etapa final (stage-5, ronda 6) emplea GRPO sobre los conjuntos E1/E8 con un usuario simulado, una técnica de RL sin modelo crítico que optimiza recompensas verificables. El autor reporta que el modelo mantiene el rendimiento en RULER ("RULER held"), lo que sugiere que el ajuste con RL no degradó la capacidad de contexto largo de la base, aunque no se aporta la cifra concreta. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo SFT previo, DPO u otras fases.

## Capacidades

- Generación de texto y razonamiento general, heredados de la base Qwen3.5-2B.
- Tool calling / function calling: el modelo está explícitamente entrenado con GRPO para este fin, con métrica BFCL v4 de 25,3.
- Conversaciones multi-turno orientadas a agentes: métrica reportada de 10,3 en multi-turno (escala no especificada).
- Razonamiento multi-paso en entornos simulados con usuario (entrenamiento con simulated user).
- Capacidad de contexto largo preservada según RULER ("held"), sin cifra pública.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- No se reportan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Agentes de function calling en producción: el modelo está entrenado con GRPO específicamente para invocar herramientas, por lo que encaja en pipelines donde un LLM ligero debe seleccionar y rellenar llamadas a APIs con esquemas JSON.
- Automatización de atención al cliente multi-turno: su entrenamiento con usuario simulado y su métrica multi-turno lo hacen adecuado para diálogos con varios turnos donde se requiere mantener estado y llamar a herramientas de consulta.
- Orquestación de tareas en entornos de investigación: al ser un MoE de 2,7B con exportación para vLLM, puede desplegarse como componente de un sistema mayor para enrutar subtareas.
- Evaluación comparativa de técnicas de upcycling MoE: sirve como referencia reproducible para estudiar el efecto del upcycling y del GRPO en modelos pequeños.
- Prototipado de asistentes con contexto largo: si se confirma la ventana de contexto de la base Qwen3.5-2B, podría usarse para resumir documentos extensos, aunque la falta de cifra pública limita la confianza.
- Experimentación académica con RL verificable: el checkpoint y el script de exportación permiten reproducir el pipeline de GRPO con recompensas de tool calling.
- Despliegue en entornos con restricciones de VRAM: al ser un MoE de ~2,7B, es candidato para GPUs de consumo si se cuantiza, aunque no se publican recetas de cuantización.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| BFCL v4 | 25,3 | Reportado por el autor en la model card |
| Multi-turn | 10,3 | Escala no especificada |
| RULER | "held" | Sin cifra; el autor indica que se mantiene |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible. No se deben inferir cifras no reportadas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,73B parámetros en BF16 se requieren aproximadamente 5,5 GB solo para pesos, más overhead de KV cache y activaciones; en FP8/INT8 bajaría a ~3 GB, y en INT4 a ~1,5-2 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados.
- GPU recomendadas: A100, H100 o L40S para despliegue en vLLM con el plugin Loom; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en BF16 para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090, 3090, 4080 y similares con al menos 8-12 GB de VRAM en cuantización, aunque no se publican recetas oficiales.
- Opciones de despliegue: el autor indica formato de exportación para el plugin de vLLM de Loom; no se mencionan llama.cpp, Ollama ni TGI. La conversión a GGUF no está documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Loom-MOE-2B-Final | 2,73B (MoE) | no disponible | other | Hugging Face (0 descargas) |
| Qwen3.5-2B (base) | ~2B denso | no disponible en esta ficha | según Qwen | Amplia |
| Otros MoE pequeños (p. ej. variantes upcycled de 2-3B) | 2-3B | variable | variable | variable |

La comparación cuantitativa con alternativas no es posible porque no se publican benchmarks comparables ni el texto de la licencia. El modelo base Qwen3.5-2B es el referente natural, pero no se aportan métricas del mismo en la información disponible.

## Limitaciones y advertencias

- Licencia "other" sin texto visible: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor antes de usarlo en producción.
- Ausencia de idiomas declarados: no se garantiza soporte multilingüe ni calidad en castellano.
- Métricas modestas: BFCL v4 de 25,3 y multi-turno de 10,3 sugieren un rendimiento limitado en tool calling comparado con modelos frontera; adecuado para prototipos, no para producción crítica sin evaluación propia.
- Riesgo de alucinación inherente a modelos de 2-3B, especialmente en tareas de razonamiento complejo y matemáticas.
- Contexto no documentado: no se publica la longitud de ventana, lo que impide planificar casos de uso con documentos largos.
- Modelo de investigación: 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento comunitario ni issues resueltos.
- Dependencia de un plugin específico de vLLM (Loom): la portabilidad a otros motores de inferencia no está garantizada.
- Sin datos de sesgos: no se ha publicado ninguna evaluación de sesgos ni de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Praha-Labs/Loom-MOE-2B-Final
- Model card del autor: incluida en la página de Hugging Face arriba indicada
- Repositorio de código (`train.py`, `serve/export_hf.py`): no disponible públicamente en la información proporcionada
- Paper o blog técnico: no disponible
- Demo: no disponible
