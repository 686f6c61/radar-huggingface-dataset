# Sec365/sec365-rca-1

## Resumen

Sec365 RCA-1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) de 128,2 millones de parámetros totales (33,8 millones activos por token) entrenado desde cero por el autor Sec365. No parte de ningún modelo base de terceros: tokenizer, arquitectura y entrenamiento son propios, implementados en PyTorch puro. Su propósito es actuar como política de un agente ReAct que diagnostica la causa raíz de tormentas de alarmas en una red 5G simulada, llamando a herramientas (consultas de alarmas, KPIs, topología y resúmenes de especificaciones 3GPP) y devolviendo las hipótesis de fallo ranqueadas junto con el elemento de red culpable.

El modelo aborda un problema concreto de operaciones de red: la avalancha de alarmas correlacionadas que dificulta identificar la falla origen. En lugar de entrenar un clasificador, se le enseña a imitar el comportamiento de un profesor scriptado con acceso privilegiado a las evidencias del simulador, viendo únicamente las observaciones devueltas por las herramientas. Sobre 100 escenarios de test nunca usados para seleccionar el checkpoint, alcanza una precisión de clase de fallo (FLA@1) de 0,970 y de clase más nodo raíz de 0,770.

Es relevante como ejemplo de modelo pequeño y especializado (SLM) entrenado de forma íntegra con recursos de consumo —todo el proceso corrió en una RTX 3060 de 12 GB— y publicado bajo licencia Apache-2.0. Conviene subrayar que opera exclusivamente dentro de su propio simulador y andamiaje ReAct, y que no transfiere a datos de red reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only MoE: 18 capas (8 densas + 10 MoE), 14 expertos top-2, GQA + RoPE, SwiGLU |
| Parametros totales | 128.168.192 |
| Parametros activos | 33,8 millones por token |
| Longitud de contexto | 3.072 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con mezcla de expertos dispersa: 18 capas en total, de las cuales 8 son densas y 10 son MoE con 14 expertos y enrutamiento top-2. Incorpora atención con grouped-query attention (GQA) y RoPE, activación SwiGLU y una ventana de contexto de 3.072 tokens. El entrenamiento fue por ajuste supervisado sobre 2.000 episodios generados por un profesor scriptado (un conjunto de reglas con acceso directo a las evidencias del simulador), con un total de 4,4 millones de tokens, de los que 1 millón fueron supervisados. La función de pérdida solo computa los segmentos `Thought:` y `Action:`, de modo que el modelo aprende el formato de razonamiento y la llamada a herramientas, no las observaciones.

El proceso de entrenamiento usó crecimiento progresivo de parámetros: arrancó con 53 millones de parámetros desde inicialización aleatoria, ajustó en 500 episodios, creció a 93M y luego a 128M copiando bloques y expertos (con ruido pequeño en expertos y enrutadores nuevos), y finalmente entrenó tres épocas sobre los 2.000 episodios. Todos los datos son 100% sintéticos, generados por el simulador del propio proyecto. Las dependencias declaradas son PyTorch, tokenizers, safetensors y networkx.

## Capacidades

- Generación de texto estructurada en formato ReAct: produce líneas `Thought:` y acciones en JSON con `tool` y `args`.
- Llamada a herramientas (tool calling): `query_alarms`, `get_KPI`, `check_topology`, `lookup_3gpp_spec` y `final_answer`.
- Razonamiento multi-paso: encadena varios turnos de observación-acción (4,4 turnos de media por episodio) hasta cerrar con una respuesta final.
- Diagnóstico de causa raíz sobre 10 clases de fallo: `fiber_cut`, `handover_failure`, `ue_drop_coverage`, `ric_xapp_conflict`, `amf_overload`, `cell_misconfig`, `clock_sync_loss`, `du_crash_loop`, `slice_misconfig` y `external_interference`.
- Salida de hasta 3 hipótesis ranqueadas con clase de fallo, elemento de red, categoría y confianza.
- Capacidades multilingües: no disponible (entrenado y declarado solo en inglés).
- Capacidades de visión, audio o modo thinking: no disponibles.

## Casos de uso

- Diagnóstico de tormentas de alarmas en laboratorio: el modelo lee el resumen inicial de alarmas y consulta KPIs y topología para identificar la falla origen en un entorno 5G simulado, útil para validar runbooks antes de desplegarlos en producción.
- Evaluación de andamiajes de agentes ReAct: sirve como política de referencia reproducible (las 100 trayectorias de los escenarios 100–199 se reproducen byte a byte en la misma GPU y semilla) para comparar cambios en el prompt de sistema o en las herramientas.
- Generación de datos sintéticos de diagnóstico: al operar contra un simulador, permite producir trazas de razonamiento etiquetadas para entrenar o evaluar modelos mayores de operaciones de red.
- Formación de ingenieros de operaciones: el formato `Thought:`/`Action:` explícito hace visible la cadena de evidencia (alarmas, KPIs, dependencias topológicas) que justifica cada hipótesis, lo que resulta didáctico en escenarios de post-mortem simulados.
- Investigación en modelos pequeños especializados: con 128M parámetros totales y 33,8M activos, es un banco de pruebas asequible para estudiar enrutamiento MoE, crecimiento de parámetros y ajuste supervisado sobre trazas de agente en una sola GPU de consumo.
- Prototipado de asistentes de operaciones con tool calling: el modelo demuestra un protocolo JSON de acciones sobre herramientas de red que puede reutilizarse como especificación de interfaz en sistemas propios.
- Pruebas de robustez de protocolos de agente: la comparación documentada con Qwen2.5-3B-Instruct sin ajuste (0 de 40 episodios llegaron a `final_answer`) permite medir cuánto aporta el ajuste frente a un LLM genérico en un protocolo estricto.

## Benchmarks y rendimiento

| Conjunto | FLA@1 | FLA@3 | Clase + elemento |
|---|---|---|---|
| Escenarios 100–199 (n = 100), nunca usados en la selección del checkpoint | 0,970 ± 0,033 | 0,990 | 0,770 ± 0,082 |
| Todos los 200 escenarios | 0,955 ± 0,029 | 0,965 | 0,740 ± 0,061 |
| Profesor scriptado (reglas con acceso privilegiado), 200 escenarios | 0,960 ± 0,027 | 0,975 | 0,880 ± 0,045 |
| Qwen2.5-3B-Instruct como agente, sin ajuste (escenarios 0–39) | 0,000 | 0,000 | 0,000 |

Los intervalos ± son intervalos binomiales de 95%. Los escenarios 0–39 se usaron para elegir el checkpoint, por lo que la cifra limpia es la de los escenarios 100–199. En la clase de fallo el modelo empata con el profesor que imitó; en el elemento exacto queda 14 puntos por detrás (0,740 frente a 0,880), principalmente en fallos de célula, donde células vecinas del mismo sitio se confunden. El resultado de Qwen2.5-3B (ningún episodio llegó a `final_answer`) muestra que el protocolo no es trivial, no que RCA-1 supere a un LLM ajustado.

Acertos por clase en los 200 escenarios (clase correcta / clase y elemento correctos, de 20):

| Fallo | RCA-1 | Profesor |
|---|---|---|
| `slice_misconfig` | 20 / 20 | 20 / 20 |
| `du_crash_loop` | no disponible (tabla truncada en la información) | no disponible |

El resto de filas por clase no está disponible en la información proporcionada. Cada episodio tarda unos 30 segundos tanto en una RTX 3060 como en una CPU i5-10400F.

## Requisitos de hardware

- VRAM estimada para inferencia: con 128,2M parámetros totales y pesos en safetensors (repo de 0,5 GB), la inferencia en fp32 requiere aproximadamente 0,5 GB de pesos más overhead de activaciones y caché KV para 3.072 tokens; una GPU de 4 GB es suficiente y 12 GB dan margen amplio.
- GPU recomendadas: RTX 3060 de 12 GB es la plataforma usada por el autor; cualquier GPU consumer con 4 GB o más (RTX 3050, RTX 4060, etc.) debería bastar. No se documenta uso en A100 o H100, aunque el modelo cabe holgadamente.
- Cabe en GPU de consumo: sí, con amplio margen; también se ejecutó en CPU (i5-10400F) con latencia comparable.
- Opciones de despliegue: PyTorch nativo (librería declarada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput: aproximadamente 30 segundos por episodio completo (4,4 turnos de media) en RTX 3060 y en CPU i5-10400F. La decodificación es muestreada con temperatura 0,3; en otra GPU o en CPU las trayectorias cambian aunque la estadística no debería variar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 RCA-1 | 128,2M totales / 33,8M activos | 3.072 | Agente ReAct de RCA en 5G simulado | Apache-2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3.000M (aprox.) | no disponible en la información | LLM generalista de instrucciones | no disponible en la información | Hugging Face |
| Profesor scriptado (referencia interna) | basado en reglas | no aplica | RCA con acceso privilegiado a evidencias | no aplica | interno del proyecto |

La comparación directa con Qwen2.5-3B-Instruct se limita al protocolo de agente: sin ajuste y cuantizado en 4 bits, no completó ningún episodio de los 40 probados (0,000 en FLA@1), lo que evidencia que el formato ReAct y las herramientas requieren ajuste específico. No se dispone de otros modelos comparables de la misma categoría (SLM especializado en RCA de telecomunicaciones) en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona dentro de su propio simulador y andamiaje ReAct; el autor declara explícitamente que no transfiere a datos de red reales.
- Entrenado exclusivamente con datos sintéticos (100% generados por el simulador), por lo que los sesgos reflejan las reglas del profesor scriptado y la distribución del simulador, no la realidad operativa.
- Confusión entre células vecinas del mismo sitio en fallos de célula, lo que explica la brecha de 14 puntos en precisión de elemento exacto frente al profesor (0,740 frente a 0,880).
- Contexto limitado a 3.072 tokens, suficiente para el resumen de alarmas del simulador pero restrictivo para tormentas de mayor volumen.
- Solo idioma inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación en la clase o el elemento cuando la evidencia de las herramientas es ambigua; el modelo emite hasta 3 hipótesis con confianza, lo que mitiga parcialmente el problema.
- Reproducibilidad dependiente del hardware y la semilla: las trayectorias byte a byte solo se garantizan en RTX 3060 con semilla 42; en CPU u otra GPU la decodificación muestreada produce trayectorias distintas.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de validación en redes reales desaconseja su despliegue en producción sin un ajuste y una evaluación propios.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso externo ni de mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/sec365-rca-1
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
