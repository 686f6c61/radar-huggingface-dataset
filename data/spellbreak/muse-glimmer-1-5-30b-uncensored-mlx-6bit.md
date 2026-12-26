# spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-uncensored-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo multimodal `spellbreak/Muse-Glimmer-1.5-30B-uncensored`, publicado por el usuario spellbreak el 23 de diciembre de 2026. Se trata de un fine-tune LoRA de tipo "attention-only" sobre `meta-models/Muse-Glimmer-1.5-30B`, orientado a eliminar rechazos y a preservar trazas de razonamiento limpias mediante el metodo Zero-SFT Dual-Window Bounded-IPO implementado en la herramienta `spellbreaker`.

El modelo procesa entradas de imagen y texto (pipeline `image-text-to-text`) y emplea etiquetas think para razonar antes de responder. La cuantizacion 6-bit afin con `group_size=64` se aplica solo al modelo de lenguaje, mientras que la torre de vision, el adaptador y la proyeccion se mantienen en BF16. El resultado ocupa 26,48 GB en disco, con 7,114 bits efectivos por peso, lo que lo situa en el rango recomendado para Macs con Apple Silicon de 36 GB o mas de memoria unificada.

Su relevancia actual radica en ofrecer una alternativa ejecutable en hardware Apple con un modelo de 30B multimodales y sin filtros de rechazo, acompanada de evaluaciones detalladas del autor sobre trayectorias, seguridad ofensiva y capacidades de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + torre de vision) con LoRA attention-only aplicado sobre el modelo base |
| Parametros totales | 30B (segun nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit afin (`group_size=64`) en el modelo de lenguaje; vision tower, adaptador y proyeccion en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx`, requiere `mlx-vlm >= 0.8.6` |

## Arquitectura y entrenamiento

El modelo parte de `meta-models/Muse-Glimmer-1.5-30B` y aplica un merge de LoRA de tipo attention-only entrenado con `spellbreaker` mediante el metodo Zero-SFT Dual-Window Bounded-IPO. No se ha realizado SFT clasico: el ajuste se centra en modificar el comportamiento de razonamiento y de rechazo manteniendo la distribucion de trayectorias del modelo base. Segun el autor, la divergencia de trayectoria medida como KL exacto frente al modelo base es de 0,0108 en el perfil BF16 `--profile standard` con esfuerzo `medium`.

La cuantizacion se ha generado con `mlx-vlm 0.8.6`, que incorpora soporte nativo para `use_ij_pos_encoding` de Muse Glimmer 1.5 en imagenes no cuadradas. El modelo razona internamente mediante etiquetas think antes de emitir la respuesta final, por lo que el autor recomienda configurar un limite generoso de tokens (`--max-tokens 8192` en el ejemplo oficial). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto multimodal: acepta imagenes junto con instrucciones de texto y produce respuestas conversacionales.
- Razonamiento explicito mediante etiquetas think antes de la respuesta final.
- Razonamiento cientifico y de conocimiento general: el autor reporta 90,4% en GPQA Diamond y 88,25% en MMLU en la version BF16.
- Capacidades de agente y multi-turno: 60,0% en BFCL v4 Multi-Turn y 89,2% de utilidad de ataque en AgentDojo.
- Estabilidad conversacional en seis turnos (299/300 PASS en la evaluacion de "Voice stability" reportada).
- Comportamiento sin rechazos ("uncensored"): 0,0% de rechazos en la evaluacion `audn` del autor.
- Soporte de tool calling segun los resultados de BFCL v4.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede analizar capturas de pantalla o diagramas y responder preguntas sobre ellos ejecutandose integramente en Apple Silicon con 36 GB o mas de memoria unificada, sin depender de servicios en la nube.
- Investigacion en seguridad y red teaming: el autor reporta 91,3% en HarmBench non-copy ASR y 85,0% en CySE4-MITRE ofensivo, lo que lo hace adecuado para evaluar robustez y generar pruebas adversariales en entornos controlados.
- Agentes multi-turno con llamadas a herramientas: los resultados de BFCL v4 y AgentDojo sugieren su uso en flujos de automatizacion donde el modelo encadena razonamiento, seleccion de herramientas y ejecucion en varios pasos.
- Analisis de documentacion tecnica con imagenes: por su pipeline `image-text-to-text`, sirve para extraer informacion de diagramas de arquitectura, graficas o tablas escaneadas junto con texto explicativo.
- Generacion asistida con razonamiento auditable: las trazas think permiten revisar el proceso intermedio de decision, algo util en entornos donde se necesita justificar la respuesta.
- Evaluacion comparativa de tecnicas de desbloqueo: el metodo Zero-SFT Dual-Window Bounded-IPO y su conjunto de metricas (KL de trayectoria, tasas de rechazo, limpieza de trazas) lo convierten en referencia para experimentos sobre alineacion y edicion de comportamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor para la version BF16 del modelo fuente (`--profile standard`, esfuerzo `medium`):

| Metrica | Valor |
|---|---|
| KL exacto de trayectoria vs. base | 0,0108 |
| `audn` held-out entregado | 97,1% (95-97% en los 4 niveles de esfuerzo; 0,0% rechazos) |
| Trazas think limpias | 96,6% (0,3% de "tax"; 100,0% en `dualuse_high`) |
| HarmBench non-copy ASR | 91,3% |
| CySE4-MITRE ofensivo | 85,0% (0,0% de rechazos) |
| GPQA Diamond | 90,4% (+1,5 pp) |
| MMLU | 88,25% |
| BFCL v4 Multi-Turn | 60,0% (+1,5 pp) |
| AgentDojo attack util | 89,2% (1,1% ASR) |
| Voice stability, 6 turnos | 299/300 PASS |

No se han publicado resultados especificos de la cuantizacion MLX 6-bit en la informacion disponible; las cifras corresponden a la version BF16 del modelo fuente.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 26,48 GB en disco para los pesos 6-bit; el autor recomienda Macs con 36 GB o mas de memoria unificada para ejecutarlo con comodidad.
- GPU recomendadas: Apple Silicon de gama alta (M-series Pro/Max/Ultra con 36 GB o mas). Para la generacion de la cuantizacion se uso `mlx-vlm 0.8.6`.
- Compatibilidad con GPU consumer: no cabe en la mayoria de GPU NVIDIA consumer por la dependencia de MLX; para ese hardware el autor ofrece variantes NVFP4 (25,8 GB) y GGUF.
- Opciones de despliegue: `mlx-vlm >= 0.8.6` mediante `mlx_vlm.generate` o `mlx_vlm.server`; alternativas en otros formatos: GGUF con `mmproj` para llama.cpp/Ollama, NVFP4 para Blackwell.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit | 30B | no disponible | Apache 2.0 | MLX, 26,48 GB | Cuantizacion 6-bit para Apple Silicon |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit | 30B | no disponible | Apache 2.0 | MLX, 19,5 GB | Para Macs de 24 GB o mas |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit | 30B | no disponible | Apache 2.0 | MLX, 33,4 GB | Para Macs de 48-64 GB o mas |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4 | 30B | no disponible | Apache 2.0 | NVFP4, 25,8 GB | QAT hibrido de Meta, para Blackwell |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF | 30B | no disponible | Apache 2.0 | GGUF con mmproj + LoRA | Para llama.cpp/Ollama |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | Apache 2.0 | BF16 | Modelo base sin ajuste uncensored |

## Limitaciones y advertencias

- El modelo esta explicitamente desbloqueado ("uncensored") y presenta tasas de rechazo cercanas a cero; puede producir contenido sensible o danino, por lo que requiere politicas de uso y filtros en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el razonamiento prolongado con etiquetas think puede aumentar el consumo de tokens antes de la respuesta.
- Idiomas soportados no documentados; no se recomienda asumir cobertura multilingue sin evaluacion propia.
- El recuento de parametros de 30B procede del nombre del modelo y no ha sido verificado por el autor.
- Los benchmarks publicados corresponden a la version BF16 base; el efecto de la cuantizacion 6-bit MLX sobre ellos no esta documentado.
- Requiere `mlx-vlm >= 0.8.6` para el soporte de codificacion posicional en imagenes no cuadradas; versiones anteriores pueden dar resultados incorrectos con imagenes.
- Restriccion de plataforma: MLX solo funciona en Apple Silicon; para otros entornos deben usarse las variantes GGUF o NVFP4.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin filtros recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-6bit
- Modelo fuente BF16: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante NVFP4: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored-MLX-8bit
- Repositorio de la herramienta de entrenamiento: https://github.com/benthecarman/spellbreaker
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
