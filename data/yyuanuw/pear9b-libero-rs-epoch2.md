# yyuanuw/PEAR9B-LIBERO-RS-epoch2

## Resumen

PEAR9B-LIBERO-RS-epoch2 es un checkpoint de investigación publicado en Hugging Face por el usuario yyuanuw, que corresponde al run `small9b/s9_rs` en su época 2. Se trata de una política PEAR (policy) afinada sobre LIBERO (entorno de benchmark de manipulación robótica) y exportada como pesos en formato safetensors bajo el identificador de arquitectura `qwen3_5`.

El modelo tiene 9.409.813.744 parámetros totales (≈9,4 mil millones) y un repositorio de 18,8 GB, lo que cuadra con pesos en bf16/fp16 sin estado del optimizador. La model card indica que se ha fine-tuneado con pérdidas de predicción de observación (observation-prediction losses) y rejection sampling, y que se evalúa con el harness PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO (ext3500_p3k).

Es relevante ahora como material de investigación reproducible para quienes trabajan en políticas robóticas basadas en modelos de lenguaje y visión: no es un modelo generalista listo para Producción, sino un checkpoint de laboratorio centrado en la ejecución de tareas de manipulación en el bancos de pruebas LIBERO. La información pública disponible es escasa: no hay licencia, idiomas ni pipeline declarados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (tag de arquitectura: `qwen3_5`) |
| Parametros totales | 9.409.813.744 (~9,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors originales en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 18,8 GB |
| Estado | Checkpoint de investigación (epoch 2), solo pesos (sin optimizer state) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá del tag `qwen3_5`, lo que sugiere una base de la familia Qwen (previsiblemente un transformer denso con componentes multimodales, dado el uso en robótica). Los pesos ocupan 18,8 GB para 9,4 B de parámetros, consistente con un almacenamiento de 16 bits por parámetro (bf16/fp16) más los ficheros auxiliares.

El entrenamiento corresponde al run `small9b/s9_rs` y al checkpoint `epoch2`. Según el autor, se aplicaron pérdidas de predicción de observación y rejection sampling sobre una política PEAR. No se especifican número de tokens, composición del dataset de entrenamiento, ni si hubo RLHF o DPO; tampoco hay detalles sobre innovaciones técnicas como decodificación especulativa o atención lineal. La evaluación recomendada es mediante el harness PEAR a bajo esfuerzo de razonamiento sobre LIBERO-Plus/PRO con la configuración `ext3500_p3k`.

## Capacidades

- Ejecución de políticas de manipulación robótica en el entorno LIBERO, presumiblemente con observaciones visuales y salida de acciones (la model card no detalla el espacio de acción).
- Razonamiento de bajo esfuerzo: el autor recomienda evaluar con "low reasoning effort", lo que sugiere que el modelo soporta modos de razonamiento, aunque no se especifican sus etiquetas en la model card.
- Aprendizaje por predicción de observación: capacitado para predecir estados visuales futuros como señal de entrenamiento.
- Rejection sampling aplicado durante el ajuste para filtrar trayectorias.
- No se documentan capacidades de generación de texto libre, tool calling, agentes multi-paso, multilingüismo, visión general, audio, matemáticas ni código.
- Evaluación contemplada en LIBERO-Plus y LIBERO-PRO con la extensión `ext3500_p3k`.

## Casos de uso

- Investigación en políticas robóticas: reproducción del run `small9b/s9_rs` epoch 2 con el harness PEAR para comparar curvas de aprendizaje en LIBERO-Plus.
- Ablación de pérdidas de predicción de observación: comparar este checkpoint con variantes sin esas pérdidas en el mismo banco de pruebas.
- Estudio de rejection sampling en ajuste de políticas: medir cómo el muestreo por rechazo afecta la tasa de éxito en LIBERO-PRO con `ext3500_p3k`.
- Evaluación de razonamiento de bajo coste en robótica: analizar si el modo "low reasoning effort" reduce latencia sin perder éxito en tareas de LIBERO.
- Punto de partida para fine-tuning posterior: al ser un checkpoint intermedio (epoch 2) de Qwen3.5 9B adaptado a LIBERO, puede servir como inicialización para nuevas políticas robóticas.
- Referencia en benchmarks internos: incorporar el resultado de este checkpoint en tablas comparativas de métodos PEAR frente a políticas tipo VLA.
- Reproducción de infraestructura de evaluación: validar pipelines de carga de safetensors y ejecución con el harness PEAR en clústeres de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,4 B de parámetros, unos 19 GB en 16 bits (bf16/fp16); ~5,5 GB en int4; ~10,5 GB en int8 (estimaciones calculadas a partir del número de parámetros, no facilitadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB para inferencia cómoda en 16 bits.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090/4080 con pesos en 16 bits, siempre que el espacio de activación y las observaciones visuales no excedan el presupuesto de memoria; en int4 cabría en GPUs de 8-12 GB.
- Opciones de despliegue: no se documentan; al exportarse como safetensors de la familia `qwen3_5`, sería compatible con marcos estándar de la propia familia y con el harness PEAR mencionado. No hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yyuanuw/PEAR9B-LIBERO-RS-epoch2 | 9,4 B | no disponible | Politica robótica LIBERO | no disponible | Hugging Face (repo público) |
| Politicas VLA tipo OpenVLA / RT-2 | no disponible | no disponible | Manipulacion robotica | no disponible | no disponible |

No se han encontrado modelos comparables documentados en la informacion proporcionada; el autor señala únicamente la familia de checkpoints PEAR (run `small9b/s9_rs`) y benchmarks LIBERO como referencias.

## Limitaciones y advertencias

- Es un checkpoint de investigación (epoch 2), no un modelo final ni validado para producción.
- Solo incluye pesos: no hay estado del optimizador ni configuración de entrenamiento detallada.
- No hay licencia declarada en el Hub, por lo que el uso comercial queda sin autorización explícita.
- No se indican idiomas ni pipeline; no debe asumirse capacidad de generación de texto general.
- El rendimiento solo se ha definido en el harness PEAR con LIBERO-Plus/PRO y `ext3500_p3k`; fuera de ese entorno no hay garantías.
- El autor recomienda "low reasoning effort"; resultados a mayor esfuerzo de razonamiento no están documentados.
- La etiqueta de arquitectura `qwen3_5` sugiere dependencia de código reciente de la familia Qwen, lo que puede dificultar la carga en versiones antiguas de las bibliotecas.
- Riesgo de sobreajuste al conjunto LIBERO y de baja transferencia a otros bancos de pruebas robóticos.
- No se documentan sesgos, tasas de alucinación ni límites de contexto.
- El tamaño del repo (18,8 GB) exige almacenamiento y ancho de banda considerables para su descarga y verificación.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR9B-LIBERO-RS-epoch2
- Run y epoch citados en la model card: `small9b/s9_rs`, `epoch2`
- Benchmarks mencionados: LIBERO-Plus, LIBERO-PRO (configuración `ext3500_p3k`, harness PEAR)
