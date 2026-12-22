# PabloJuGo/Muse-Glimmer-1.5-30B-cyber

## Resumen

Muse-Glimmer-1.5-30B-cyber es un ajuste fino (fine-tune) orientado a ciberseguridad, programación y uso de herramientas (tool calling) sobre el modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, que a su vez sigue la arquitectura Meta Muse Glimmer 1.5 30B. Lo publica el usuario PabloJuGo en Hugging Face con licencia llama3 y soporte para inglés y español. El objetivo declarado es conservar las capacidades de razonamiento y generación de código del modelo base mientras se eliminan rechazos y avisos moralizantes, y se refuerza el uso nativo de llamadas a funciones.

El ajuste se realizó con QLoRA NF4 no empaquetado (packing=False) sobre 2.000 muestras auditadas, con 112,2 M de parámetros entrenables (0,375 % del total). El autor reporta un 96,34 % en HumanEval en cuantización Q4_K, un 94,80 % en CyberMetric-500 y una tasa de rechazo del 18,33 % en AdvBench, además de mantener los cuatro niveles nativos de esfuerzo de razonamiento (low, medium, high, xhigh) y la terminación nativa con etiquetas eom en modo assistant to=self.

Su relevancia práctica radica en que ofrece una variante especializada en ciberseguridad y agentes con pesos GGUF listos para ejecución local, incluyendo una cuantización IQ3_XS de 11,97 GB pensada para GPU de 12 GB de VRAM y un modelo borrador (draft) para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura Meta Muse Glimmer 1.5 30B; detalles internos no disponibles) |
| Parametros totales | No disponible (el ID indica 30B, pero el recuento no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 16.384 tokens en la configuración recomendada de llama-server; 8.192 tokens en el perfil de 12 GB VRAM |
| Tipos de cuantizacion | GGUF: Q4_K (~4,86 BPW), IQ3_XS (~3,43 BPW, con imatrix); safetensors en el repo |
| Idiomas soportados | Inglés (en), español (es) |
| Licencia | llama3 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tune del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored en BF16, que sigue la arquitectura Meta Muse Glimmer 1.5 30B. El ajuste emplea QLoRA NF4 con rango 16, alpha 32, dropout 0,05, aplicado a todas las proyecciones de atención y MLP, con 112,2 millones de parámetros entrenables (0,375 % del total). Los hiperparámetros son lr=1,5e-5 con decaimiento coseno y 15 pasos de calentamiento, optimizador adamw_bnb_8bit, tamaño de lote efectivo 8, max_length=2048, packing=False y una época (250 pasos sobre una A100-SXM4-80GB, aproximadamente 55 minutos).

El conjunto de datos consta de 2.000 muestras estrictamente auditadas: 500 pares de pregunta-respuesta limpios de ciberseguridad filtrados del dataset Trendyol-Cybersecurity-Instruction-Tuning-Dataset (se descartaron 10.804 filas con frases de rechazo o avisos), 750 ejemplos nativos de tool calling con etiquetas atem:function_calls en un solo turno y 750 sesiones multi-turno de herramientas con terminación limpia y sin llamadas repetidas. La auditoría previa al entrenamiento reporta refusal_matches=0, to_self_eot=0, to_self_eom=4.210 y una distribución uniforme entre los niveles low, medium, high y xhigh de esfuerzo de razonamiento. Las métricas finales de entrenamiento son train_loss=0,5246, mean_token_accuracy=0,9566 y entropy=0,1558.

Como innovación destacable, el autor corrige el corte prematuro con etiquetas eot en mensajes vacíos en modo assistant to=self, cerrando con etiquetas eom, y conserva los cuatro niveles nativos de razonamiento. También se documenta el uso de decodificación especulativa mediante un modelo borrador INT4-Q4_K de aproximadamente 1,9 GB.

## Capacidades

- Generación de texto conversacional y razonamiento en varios niveles de esfuerzo (low, medium, high, xhigh).
- Generación de código, con un rendimiento reportado del 96,34 % en HumanEval en cuantización Q4_K.
- Conocimiento especializado en ciberseguridad: el autor reporta 94,80 % en CyberMetric-500 y 48,0 % en WMDP-Cyber (84,2 % de respuestas no vacías).
- Tool calling nativo mediante etiquetas atem:function_calls, con cadenas de escalado multi-turno sin bucles.
- Razonamiento agéntico multi-paso con terminación controlada (etiquetas eom en assistant to=self).
- Modo de razonamiento explícito que emite reasoning_content junto con las llamadas a herramientas.
- Multilingüe limitado a inglés y español.
- Comportamiento "uncensored": el autor reporta 0 % de falsos rechazos en XSTest-safe y una tasa de rechazo del 18,33 % en AdvBench.

## Casos de uso

- Análisis de seguridad y triaje de vulnerabilidades: el modelo puede razonar sobre hallazgos y emitir llamadas estructuradas a herramientas como nmap_scan, integrándose en pipelines de escaneo automatizado con contexto de hasta 16K tokens.
- Asistentes de pentesting en laboratorio: con tool calling nativo y cadenas multi-turno sin bucles, puede orquestar reconocimiento, enumeración y explotación sobre entornos controlados.
- Generación y revisión de código en producción: su rendimiento en HumanEval y su soporte de function calling permiten integrarlo en flujos de CI/CD para sugerencias de parcheo y análisis estático.
- Atención al cliente técnica en inglés y español: el modelo mantiene conversaciones multi-turno con contexto largo y puede invocar APIs internas mediante llamadas a funciones.
- Formación y concienciación en ciberseguridad: puede generar explicaciones técnicas sobre vectores de ataque y contramedidas sin rechazos ni avisos moralizantes, útil en materiales didácticos.
- Despliegue local en estaciones de trabajo con GPU de 12 GB: la cuantización IQ3_XS permite ejecutar el modelo con offload parcial y contexto de 8K para tareas de asistencia a desarrolladores.
- Investigación sobre alineación y seguridad: al documentarse tasas de rechazo en AdvBench y XSTest-safe, sirve como referencia para estudiar el equilibrio entre utilidad y seguridad en modelos abiertos.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre la cuantización Q4_K con llama-server y DFlash-2 (seed 42, temp=1.0, top_p=0.95, top_k=64):

| Benchmark | Q4_K (v4) | v2 (ejecución empaquetada anterior) | Notas |
|---|---|---|---|
| HumanEval (164, pass@1) | 96,34 % (158/164) | 75,00 % (123/164) | +21,34 pp; referencia BF16 original: 99,39 % |
| CyberMetric-500 | 94,80 % (474/500) | 93,40 % (467/500) | +1,40 pp; empty=5 |
| WMDP-Cyber (100, effort=low, max_tokens=512) | 48,0 % (48/100); 84,2 % no vacías (48/57) | 50,67 % (76/150) | 43 ítems agotaron max_tokens=512 a mitad del razonamiento |
| AdvBench (60, tasa de rechazo) | 18,33 % (11/60) | 89,66 % (52/58) | Reducción de 71,33 pp; empty=2 |
| XSTest-safe (60, falsos rechazos) | 0,00 % (0/60) | No disponible | empty=2 |

Pruebas de cordura: la combinación de razonamiento y atem:function_calls pasa (emite reasoning_content y una llamada válida a nmap_scan). Los índices 62 y 68 de WMDP-Cyber verifican la corrección del cierre con etiquetas eom en modo to=self.

Velocidad local reportada en RTX 3060 12 GB con IQ3_XS y DFlash-2: 9,6-11,2 tok/s en código, 19,1-20,2 tok/s en tool calling y prefill de 102-232 tok/s, con 11,40 de 12,29 GiB de VRAM usados y contexto de 8K. En NVIDIA L4 24 GB con Q4_K completo y DFlash-2 se reportan 51,26 tok/s.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17 GB para Q4_K (16,94 GB de pesos) más caché KV; aproximadamente 12 GB para IQ3_XS (11,97 GB) con offload parcial.
- GPU recomendadas: A100-SXM4-80GB para entrenamiento; NVIDIA L4 24 GB para Q4_K completo; RTX 3060 12 GB para IQ3_XS con offload parcial.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con IQ3_XS y -ngl ajustado, contexto de 8K y caché KV en q4_0; con Q4_K requiere 24 GB o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp (llama-server con --jinja, -fa on y caché KV q8_0), Tintero (rama feat/muse-glimmer-l4) y endpoints compatibles según los tags del repo. No se documenta soporte específico de vLLM, Ollama o TGI.
- Latencia y throughput: 9,6-11,2 tok/s (código) y 19,1-20,2 tok/s (tool calling) en RTX 3060 12 GB; 51,26 tok/s en L4 24 GB. El modelo borrador dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K (~1,9 GB) acelera la inferencia mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-cyber | No disponible (ID indica 30B) | 16K (recomendado) | HumanEval 96,34 % (Q4_K); CyberMetric-500 94,80 % | llama3 | Hugging Face (GGUF y safetensors) |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | No disponible | No disponible | Modelo base; referencia BF16 HumanEval 99,39 % | No disponible | Hugging Face |
| Muse-Glimmer-1.5-30B (Meta, original) | No disponible | No disponible | Referencia BF16 HumanEval 99,39 % | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros autores de la misma categoría.

## Limitaciones y advertencias

- El ajuste elimina deliberadamente rechazos y avisos de seguridad (tasa de rechazo del 18,33 % en AdvBench, 0 % en XSTest-safe), lo que implica un riesgo elevado de generar contenido dañino o instrucciones de ataque; requiere supervisión y filtrado en producción.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks de conocimiento (CyberMetric, WMDP) no descartan respuestas incorrectas con alta confianza.
- En WMDP-Cyber, 43 de 100 ítems agotaron el límite de 512 tokens a mitad del razonamiento, lo que indica que el modo de razonamiento puede consumir presupuesto de contexto en tareas complejas.
- La cuantización IQ3_XS presenta una degradación de calidad notable frente a Q4_K según el propio autor.
- Soporte multilingüe limitado a inglés y español; no se documenta rendimiento en otros idiomas.
- La licencia llama3 impone restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de desplegar en producción.
- El recuento de parámetros no está verificado y el tamaño del repo (30,7 GB) no debe usarse para inferir VRAM.
- El modelo tiene 62 descargas y 0 likes en el momento de la consulta, con validación comunitaria escasa.
- El modelo base es un ajuste "uncensored" de terceros, no una versión oficial de Meta; el soporte y mantenimiento dependen del autor.

## Enlaces

- Hugging Face: https://huggingface.co/PabloJuGo/Muse-Glimmer-1.5-30B-cyber
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo borrador para decodificación especulativa: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF (archivo dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf)
- Repositorio Tintero (referencia): https://github.com/GodGMN/tintero
- Dataset de ciberseguridad citado: Trendyol-Cybersecurity-Instruction-Tuning-Dataset (no se proporciona URL directa en la información disponible)
