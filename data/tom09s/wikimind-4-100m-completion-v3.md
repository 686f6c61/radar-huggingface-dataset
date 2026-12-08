# Tom09S/wikimind-4-100M-completion-v3

## Resumen

WikiMind 4 100M Completion v3 es un modelo de lenguaje de tipo Llama entrenado desde cero por Tom09S, un autor individual, orientado especificamente a la completacion de texto en frances (sugerencia del siguiente token o palabra, aceptada con la tecla TAB). No es un modelo conversacional ni de instrucciones: su proposito es asistir en la escritura predictiva, un nicho poco cubierto por los modelos generalistas actuales.

El modelo cuenta con 101.026.560 parametros totales, una ventana de contexto de 512 tokens y un tokenizador SentencePiece BPE de 24000 tokens. Se distribuye en safetensors fp16 y en formato GGUF (f16 y q8_0), lo que permite su ejecucion tanto en GPU como en CPU. Su licencia es CC BY-SA 4.0 y solo declara soporte para frances.

Su relevancia radica en que demuestra que un modelo de ~100M de parametros entrenado de forma reproducible sobre corpus web y enciclopedicos en frances puede alcanzar perplejidades competitivas (9.96 en Wikipedia, 9.21 en prompts reales) para tareas de autocompletado, con latencias de decenas de milisegundos en GPU y algo mas de 150 ms en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (entrenado desde cero) |
| Parametros totales | 101.026.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | fp16 (safetensors), GGUF f16, GGUF q8_0 |
| Idiomas soportados | frances (fr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, GGUF |
| Tokenizador | SentencePiece BPE, 24000 tokens |
| Tamano del repositorio | 3.1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con la configuracion tipica de la familia Llama, aunque entrenado desde cero y no derivado de un modelo preexistente. El entrenamiento se realizo en dos fases: una primera sobre Wikipedia en frances y FineWeb-2 FR, y una segunda (continued pretraining) sobre Wikipedia FR limpiada, FineWeb-2 en variantes de alta calidad y filtrada, y prompts en frances. El autor menciona el uso de una perdida de "unlikelihood" contra las repeticiones, una tecnica de penalizacion durante el entrenamiento para reducir la generacion en bucle.

No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La innovacion destacable es el enfoque de entrenamiento anti-repeticion y la optimizacion para latencia baja en completacion de siguiente token, con metricas especificas de "siguiente palabra exacta" (0.27) y "fin de palabra exacta" en test estricto con generacion glotona (0.0117).

## Capacidades

- Completacion de texto en frances: prediccion del siguiente token o palabra, pensada para integracion en editores con aceptacion mediante TAB.
- Generacion de texto corto y continuacion de fragmentos dentro de una ventana de 512 tokens.
- Modelo base de completacion, no ajustado para instrucciones ni para dialogo multi-turno.
- No dispone de soporte declarado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Sin capacidades de vision, audio ni modo de razonamiento extendido.
- Multilingue limitado: solo se declara frances; no se garantiza calidad en otros idiomas.

## Casos de uso

- Autocompletado en editores de texto y IDE para frances: el modelo sugiere la siguiente palabra con una latencia de 69.1 ms en GPU para 4 tokens, adecuada para interaccion en tiempo real.
- Asistencia a la escritura en procesadores de texto: integrado como motor de prediccion de siguiente palabra aceptada con TAB, reduce pulsaciones en redaccion de documentos en frances.
- Generacion de borradores de parrafos cortos: con contexto de 512 tokens puede continuar fragmentos de articulos, correos o notas dentro de ese limite.
- Herramientas educativas de aprendizaje de frances: prediccion de palabras para ejercicios de escritura y vocabulario, con perplejidad baja en prompts reales (9.21).
- Prototipado e investigacion en modelos pequenos: al ser entrenado desde cero y con licencia CC BY-SA 4.0, sirve como base reproducible para experimentos de scaling a ~100M de parametros.
- Despliegue en entornos con recursos limitados: la version GGUF q8_0 permite ejecucion en CPU con latencia de 157.7 ms para 4 tokens, viable en portatiles sin GPU dedicada.
- Filtrado y normalizacion de texto frances: la perplejidad del modelo puede usarse como señal para detectar texto anomalo o de baja calidad en corpus.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Siguiente palabra exacta | 0.27 |
| Fin de palabra exacta (test estricto, generacion glotona) | 0.0117 |
| Perplejidad Wikipedia | 9.96 |
| Perplejidad web HQ | 17.49 |
| Perplejidad web filtrado | 21.93 |
| Perplejidad prompts reales | 9.21 |
| Perplejidad conversacion | 6.95 |
| Proporcion de generaciones en bucle (glotona) | v2: 0.6562; v3: 0.6813 |
| Latencia 4 tokens (GPU) | 69.1 ms |
| Latencia 4 tokens (CPU) | 157.7 ms |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0.2 GB para los pesos (101M de parametros), mas overhead de activaciones y contexto, en torno a 0.5-1 GB en total.
- VRAM estimada en GGUF q8_0: aproximadamente 0.1 GB para los pesos, con overhead minimo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas con suficiente memoria compartida. Tambien es viable en A100 o H100, aunque sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas de los ultimos anos.
- Opciones de despliegue: transformers (safetensors), llama.cpp y Ollama (GGUF), text-generation-inference (el repo declara endpoints compatibles). vLLM es posible pero no esta confirmado en la informacion disponible.
- Latencia: 69.1 ms en GPU y 157.7 ms en CPU para generar 4 tokens, segun el autor. No se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| WikiMind 4 100M Completion v3 | 101M | 512 | fr | CC BY-SA 4.0 | safetensors, GGUF |
| Modelos de completacion tipo GPT-2 small | ~124M | 1024 | en (principalmente) | MIT / otras | safetensors, GGUF |
| Modelos Llama pequenos ajustados a frances | variable | variable | fr | variable | variable |

No se dispone en la informacion proporcionada de resultados comparativos directos con alternativas de la misma categoria. La comparativa con GPT-2 small es orientativa por tamano y proposito de completacion, pero no se han publicado metricas cruzadas.

## Limitaciones y advertencias

- Modelo de completacion, no de instrucciones: no debe esperarse comportamiento conversacional ni seguimiento de ordenes complejas.
- Ventana de contexto muy limitada (512 tokens), insuficiente para documentos largos o dialogo multi-turno extenso.
- Proporcion elevada de generaciones en bucle en modo glotono (0.6813 en v3, superior a 0.6562 en v2), lo que indica que la penalizacion anti-repeticion no elimina el problema y requiere estrategias de muestreo o post-procesado.
- Precision de fin de palabra muy baja en test estricto (0.0117), lo que limita su uso como corrector ortografico o completador de palabras exactas.
- Solo entrenado y validado en frances; el rendimiento en otros idiomas no esta garantizado y probablemente sea deficiente.
- Licencia CC BY-SA 4.0: permite uso comercial pero impone atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede ser restrictivo para productos propietarios.
- Riesgo de sesgos y alucinaciones inherente a un modelo entrenado sobre corpus web (FineWeb-2) sin etapas documentadas de alineacion o filtrado de sesgos.
- Sin datos publicados sobre composicion del dataset de entrenamiento, numero de tokens ni proceso de limpieza, lo que dificulta la reproducibilidad y la evaluacion de riesgos.
- Modelo con 0 descargas y 1 like en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Tom09S/wikimind-4-100M-completion-v3
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados al modelo.
