# SyruneAi/mote-code-2-1.7b

## Resumen

Mote-code V2 1.7B es un modelo de lenguaje de 1.728 millones de parámetros derivado de LiquidAI/LFM3-1.7B mediante un ajuste fino con LoRA (r=32, α=64) sobre 10 capas de proyección y 2.387 muestras de SFT. Lo desarrolla SyruneAi y está orientado a generación de código, invocación de herramientas (tool calling) y tareas ejecutables como HTML/CSS y Shell, manteniendo al mismo tiempo capacidad conversacional general. Es la segunda iteración de la familia Mote-code, sucesora de Mote-code 1.7B.

El modelo se presenta como un "small language model" pensado para ejecutarse en un portátil, con un consumo de memoria de aproximadamente 1,4 GB en cuantización Q4_K_M. Su propuesta de valor es conservar la capacidad general del modelo base (86/90 en pruebas no relacionadas con identidad, idéntico a LFM3-1.7B) mientras mejora de forma medible en salidas verificables: código que se ejecuta, HTML que se renderiza y Shell que pasa comprobación de sintaxis.

La relevancia actual reside en su enfoque en evaluación por ejecución real (no solo por coincidencia de texto) y en su soporte de dos modos de inferencia (thinking activado y desactivado), con una recomendación explícita del autor de usar el modo sin thinking por su mejor rendimiento (96/100 frente a 88/100).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/LFM3-1.7B), ajuste fino con LoRA |
| Parámetros totales | 1.728.801.536 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 49k tokens verificados en uso real (configuración recomendada: 51.200) |
| Tipos de cuantización | Q4_K_M confirmado (GGUF); otras no disponibles |
| Idiomas soportados | en, zh |
| Licencia | lfm-open-license-v1.0 (etiquetada como "other") |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte del checkpoint LiquidAI/LFM3-1.7B y se ajusta mediante LoRA con rango 32 y alpha 64, aplicado sobre 10 capas de proyección. El conjunto de entrenamiento consta de 2.387 muestras de SFT. El proceso de entrenamiento usó una tasa de aprendizaje de 1,2e-4 durante una época y, posteriormente, una continuación desde el checkpoint con tasa 6e-5 durante una época adicional.

La identidad del modelo se inyecta a través de la plantilla de chat (`chat_template.jinja`): cuando el llamador no proporciona un system prompt, la plantilla añade automáticamente la persona de Mote; si se proporciona un system prompt, este prevalece y no se sobrescribe. El modelo soporta un modo de razonamiento con etiquetas think activable o desactivable en la plantilla de chat (`enable_thinking`).

## Capacidades

- Generación de código en Python (algoritmos), JavaScript, SQL (SQLite), HTML y Shell/Bash.
- Invocación de herramientas (tool calling) y function calling.
- Generación de HTML/CSS y tareas de terminal.
- Conversación general multi-turno.
- Modo de razonamiento con etiquetas think (activado/desactivado), aunque con mejor rendimiento en modo desactivado.
- Soporte bilingüe inglés y chino (con rendimiento inferior en chino según el autor).
- Identidad inyectada por plantilla de chat sin depender del modo thinking.

## Casos de uso

- Generación de funciones Python para tareas algorítmicas: el modelo resuelve 15/20 pruebas de algoritmos Python con ejecución real, adecuado para asistencia de código en entornos de desarrollo con validación posterior.
- Automatización de tareas de terminal: con 5/8 en tareas de terminal y 3/4 en Bash, puede generar scripts de shell que pasan comprobación de sintaxis, útil para pipelines de CI/CD con revisión humana.
- Desarrollo de APIs con FastAPI: 3/5 en pruebas con TestClient, apropiado para generar esqueletos de endpoints y validar con tests automáticos.
- Generación de código JavaScript: 6/6 en comprobación con `node --check`, adecuado para snippets y utilidades en proyectos web.
- Maquetación HTML: 4/4 en comprobación estructural, útil para generar estructuras HTML correctas (no así CSS complejo, con 0/3).
- Consultas SQL: 4/4 en sintaxis SQLite, apropiado para generar consultas y esquemas en aplicaciones ligeras.
- Asistente conversacional ligero en local: 96/100 en conversación general, desplegable en portátil con ~1,4 GB en Q4_K_M.
- Integración con tool calling en agentes: 38/38 en pruebas de invocación de herramientas, adecuado para orquestación de funciones en flujos automatizados.

## Benchmarks y rendimiento

| Benchmark | Mote-code V1 | Mote-code V2 |
|---|---:|---:|
| Código (33 pruebas, ejecución real) | 22/33 | 23/33 |
| Tool calling (38 pruebas) | 37/38 | 38/38 |
| HTML/CSS (8 pruebas) | 4/7 | 8/8 |
| Bash (4 pruebas) | 1/4 | 3/4 |
| Conversación general (100 pruebas) | 95/100 | 96/100 |
| — de ellas, no identidad (90) | 85/90 | 86/90 |
| Preguntas de hechos (10) | 9/10 | 8/10 |
| Sentido común (200 pruebas) | — | 142/200 |

Desglose de código por familia (V1 → V2): Python algoritmos 15/20 → 15/20; tareas de terminal 3/8 → 5/8; FastAPI (TestClient) 2/5 → 3/5; JavaScript (`node --check`) 5/6 → 6/6; HTML (estructura) 2/4 → 4/4; CSS (estructura) 0/3 → 0/3; SQL (sintaxis SQLite) 4/4 → 4/4.

Modos de inferencia: thinking desactivado 95/100 (V1) → 96/100 (V2); thinking activado 87/100 (V1) → 88/100 (V2).

## Requisitos de hardware

- VRAM/memoria estimada: ~1,4 GB en Q4_K_M (GGUF) para el conjunto del modelo en memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~2 GB de VRAM libre; también en CPU.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer moderna es suficiente.
- Opciones de despliegue: transformers (AutoModelForCausalLM, AutoTokenizer), llama.cpp (`llama-server` con `--jinja --ctx-size 51200`).
- Contexto de despliegue recomendado: 51.200 tokens de ventana (49k verificados como usables con recuperación de aguja correcta).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Mote-code V2 1.7B | 1.728.801.536 | 49k usables | lfm-open-license-v1.0 | Código, tool calling, ejecutable |
| Mote-code V1 1.7B | ~1,7B | no disponible | no disponible | Versión previa, menor rendimiento ejecutable |
| LiquidAI/LFM3-1.7B (base) | ~1,7B | no disponible | lfm-open-license-v1.0 | Modelo base generalista |

No se dispone de datos de benchmarks de terceros para una comparación con modelos de otros desarrolladores en la misma categoría.

## Limitaciones y advertencias

- Conocimiento factual limitado: en preguntas de hechos (capitales, rankings, fechas) falla con frecuencia y no declara desconocimiento (8/10 en pruebas de hechos, 142/200 en sentido común).
- CSS con múltiples restricciones: 0/3 en pruebas, no resuelto en esta versión.
- Modo thinking con dos defectos conocidos: preguntas del tipo "What is <concepto>?" pueden clasificarse erróneamente como preguntas de identidad y responder con "I am Mote 1.7B, trained by Syrune." o rechazar la respuesta; en algunos casos la respuesta completa se escribe dentro del bloque think dejando el cuerpo vacío. Se recomienda desactivar thinking por defecto.
- Recuperación de hechos en contexto largo inestable: degradación notable por encima de 32k tokens.
- Capacidad en chino inferior a la de inglés.
- Licencia lfm-open-license-v1.0: revisar términos para uso comercial antes de desplegar en producción.
- Riesgo de alucinación inherente al tamaño (1,7B) y a la ausencia de mecanismos de abstención.
- Sin datos de benchmarks de terceros ni evaluaciones independientes publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SyruneAi/mote-code-2-1.7b
- Versión previa: https://huggingface.co/SyruneAi/mote-code-1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B
