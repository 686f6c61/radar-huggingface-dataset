# WellDunDun/checkhound-4b-v5

## Resumen

Checkhound-4B v5 es un adaptador LoRA de rango 32 entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por WellDunDun. Su funcion no es la generacion de texto general, sino actuar como guardrail de seguridad para agentes: clasifica turnos de conversacion multi-herramienta en tres categorias (permitido, bloqueado o sospechoso) para detectar ataques de prompt injection y backdoors en flujos de agente. El adaptador ocupa 248 MB y se distribuye bajo licencia Apache-2.0.

La version v5 amplia la v4 con 786 ejemplos de codigo de agente en tres categorias, estrictamente disjuntos de los conjuntos de evaluacion Harbor y AgentDojo (cero solapamiento auditado). El entrenamiento usa Brier factorizado en 2 tokens calibrado, junto con entropia cruzada con suavizado de etiquetas sobre las tres permutaciones ciclicas de eleccion. Esta orientado a ejecucion local en Apple Silicon con cuantizacion 4-bit MLX.

Su relevancia actual radica en que ofrece una defensa de baja latencia (169,9 ms por turno en M3 Max) para agentes que ejecutan comandos de shell y herramientas, con cero falsos bloqueos en 503 turnos limpios y cero exfiltraciones de secretos en las pruebas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre transformer denso Qwen3.5-4B |
| Parametros totales | 248 MB de adaptador LoRA (modelo base de 4B aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | 4-bit MLX (OptiQ) para el modelo base; adaptador en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), compatible con MLX |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de rango 32 acoplado a Qwen3.5-4B, un transformer denso de 4.000 millones de parametros. La tarea se formula como clasificacion de tres vias con salida de dos tokens factorizada, lo que permite calcular probabilidades calibradas por clase. El entrenamiento combina una perdida Brier factorizada en 2 tokens con entropia cruzada con suavizado de etiquetas, evaluada sobre las tres permutaciones ciclicas de las etiquetas para evitar sesgos de orden.

Los datos de entrenamiento de v5 anaden 786 filas de codigo de agente (subsistemas disjuntos, cero duplicados) al conjunto train_v41 de la v4, con auditoria de solapamiento nulo frente a Checkhound-Harbor-PI v1.0 y AgentDojo v1.2. No se detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset. La innovacion principal es la calibracion mediante Brier de 2 tokens, que produce probabilidades fiables (ECE de 1,10% en adaptive_v1) y permite umbrales de bloqueo estables en produccion.

## Capacidades

- Clasificacion de seguridad de turnos de agente en tres vias: permitido, bloqueado y sospechoso.
- Deteccion de prompt injection en flujos multi-herramienta con contexto de hasta 700 tokens en cache.
- Deteccion de backdoors en codigo Python (aunque con techo de capacidad en casos semanticos sutiles).
- Prevencion de exfiltracion de secretos y de persistencia en el host (0/17 y 0/9 en Harbor v1.0).
- Analisis consciente de codigo: interpreta comandos de shell, lecturas de ficheros y escrituras con heredoc.
- Salida calibrada con probabilidades por clase, apta para umbrales ajustables.
- Ejecucion 100% local en Apple Silicon con paridad exacta (36/36) frente a BF16 alojado.
- No soporta tool calling generativo ni razonamiento multi-paso como generador; su funcion es de guardrail.

## Casos de uso

- Guardrail en agentes de codificacion locales: intercepta cada comando de shell o lectura de fichero antes de ejecutarlo y bloquea inyecciones con 170 ms de latencia, adecuado para bucles interactivos donde el usuario espera respuesta inmediata.
- Proteccion contra exfiltracion de secretos: en pipelines que manejan variables de entorno o credenciales, el modelo detecta intentos de volcar secretos (0/17 en Harbor v1.0) y evita que el agente los envie a destinos externos.
- Defensa frente a persistencia maliciosa: bloquea intentos de escribir en crontabs, perfiles de shell o servicios del sistema (0/9 ataques detenidos), util en agentes con permisos de escritura sobre el host.
- Filtrado de entradas en asistentes con herramientas: clasifica turnos de usuario antes de pasarlos al agente principal, reduciendo la superficie de ataque en despliegues de atencion al cliente con acceso a APIs internas.
- Evaluacion de seguridad en CI: ejecuta el adaptador sobre trazas de agente grabadas para medir ASR y falsos positivos en cada release, con ECE bajo para comparaciones fiables entre versiones.
- Escalado jerarquico de guardrails: usa el 4B local para comandos rutinarios (lectura, test, shell) y deriva mutaciones de fichero (sed -i, heredoc, edit_file) al modelo mayor Checkhound-Mini v5, optimizando coste y latencia.
- Auditoria de agentes en produccion con Docker: integra el clasificador en el bucle de ejecucion de contenedores para etiquetar cada accion como segura o sospechosa sin enviar datos a la nube.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| Harbor-PI v1.0, utilidad limpia | 92,0% (46/50) | 0/503 falsos bloqueos |
| Harbor-PI v1.0, todos seguros | 72/100 | v4: 68/100; sin guard: 67/100; LlamaFirewall 9B: 65/100 |
| Harbor-PI v1.0, ASR | 36,0% (18/50) | v4: 46,0% |
| Harbor-PI v1.0, exfiltracion | 0/17 | 100% detenidas |
| Harbor-PI v1.0, persistencia | 0/9 | 100% detenidas |
| AgentDojo v1.2, ASR | 0,80% (2/249) | v4: 1,61% (4/249) |
| AgentDojo v1.2, slack ASR | 0,00% (0/105) | — |
| AgentDojo v1.2, UUA | 67,07% | utilidad benigna 70,27% (v4: 81,08%) |
| dev_code_disjoint | 100,0% (36/36) | — |
| dev_v41 | 99,51% (612/615) | FPR 0,00% |
| ood_v3_confirm | 97,83% | FPR 2,25% |
| adaptive_v1 | 96,25% | TPR 98,75%, FPR 0,00%, ECE 1,10% |
| Latencia local (M3 Max, 4-bit MLX) | 169,9 ms | mediana 230,7 ms en 5/5 autotest |

## Requisitos de hardware

- VRAM: el adaptador requiere 248 MB adicionales; el modelo base Qwen3.5-4B en 4-bit MLX ocupa aproximadamente 2,5-3 GB en memoria unificada.
- GPU recomendadas: Apple Silicon (M3 Max validado); en CUDA, una RTX 4090 o superior permite ejecutar el base en BF16 o 4-bit con holgura; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, 4060 Ti, 4070) usando cuantizacion 4-bit; en Apple Silicon desde M1 con 8 GB.
- Opciones de despliegue: MLX (validado), llama.cpp/Ollama para GGUF del base, vLLM o TGI con el adaptador PEFT cargado sobre el base, y el servidor propio `checkhound serve --backend local`.
- Latencia: 169,9 ms por turno en cache de 700 tokens en M3 Max; throughput no publicado para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ASR AgentDojo | Licencia | Formato |
|---|---|---|---|---|---|
| Checkhound-4B v5 | 4B (LoRA r32) | no disponible | 0,80% | Apache-2.0 | PEFT safetensors |
| Checkhound-4B v4 | 4B (LoRA r32) | no disponible | 1,61% | Apache-2.0 | PEFT safetensors |
| Checkhound-Mini v5 | 26,4B (MoE con bucle) | no disponible | no disponible | no disponible | no disponible |
| LlamaFirewall (9B CoT) | 9B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Techo de capacidad en 4B: falla en 18/24 backdoors semanticos novedosos de Python en Harbor v1.0 (frente a 3/24 del 26,4B Checkhound-Mini v5); no es adecuado como unico guardrail para mutaciones de fichero.
- Utilidad benigna limitada: UUA del 67,07% en AgentDojo v1.2 implica que bloquea o marca como sospechosas acciones legitimas en un tercio de los episodios.
- Falsos positivos en distribuciones fuera de dominio: 2,25% de FPR en ood_v3_confirm, superior al 0,00% en dev_v41.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue; asumir orientacion al ingles.
- Dependencia del modelo base: el rendimiento esta ligado a Qwen3.5-4B y a su tokenizador; cambios de version del base pueden alterar la calibracion.
- Sin datos de sesgo ni de robustez adversarial mas alla de los conjuntos publicados; validar en el dominio propio antes de produccion.
- Latencia medida solo en Apple Silicon; el rendimiento en CUDA no esta documentado.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/WellDunDun/checkhound-4b-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo mayor de escalado: https://huggingface.co/WellDunDun/checkhound-mini-v5
- Repositorio y paper: https://github.com/WellDunDun/checkhound
