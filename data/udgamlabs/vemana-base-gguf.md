# udgamlabs/Vemana-Base-GGUF

## Resumen

Vemana-Base-GGUF es la version cuantizada en formato GGUF de Vemana-Base, un modelo de lenguaje de 278 millones de parametros entrenado desde cero por Udgam Labs, un laboratorio de investigacion independiente. El modelo esta especializado exclusivamente en telugu (codigo ISO `te`) y se distribuye como modelo base: su funcion es continuar texto en telugu, no seguir instrucciones ni mantener conversaciones.

La relevancia de esta publicacion esta en su enfoque de validacion: el autor documenta la conversion desde los pesos originales en transformers y verifica la equivalencia numerica con la perplejidad sobre 4.080 tokens (15,764 en el original, 15,764 en F16 y 15,765 en Q8_0) y con continuaciones greedy identicas en tres de cuatro prompts. Ademas, el modelo es lo bastante pequeno para ejecutarse en el navegador mediante llama.cpp compilado a WebAssembly con wllama, sin salir del dispositivo.

La arquitectura es un transformer con atencion completa en todas las capas, contexto de 1.024 tokens y licencia Apache-2.0. No es un modelo de proposito general: es una pieza de infraestructura linguistica para telugu, con limitaciones explicitas documentadas por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, atencion completa en todas las capas |
| Parametros totales | 278.214.226 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | Q8_0 y F16 |
| Idiomas soportados | Telugu (`te`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0 de 297 MB, F16 de 558 MB) |

## Arquitectura y entrenamiento

Vemana-Base es un transformer decoder-only entrenado desde cero, con atencion completa (no sliding window) en todas sus capas. El modelo GGUF conserva los pesos originales sin modificaciones: la unica alteracion es de metadatos, ya que el codigo de Gemma 4 en llama.cpp exige al menos una capa con sliding window, por lo que la capa 0 se marca como sliding con ventana de 4.096 tokens (la totalidad del contexto del archivo) y los mismos ajustes de rotary y cabezas que el resto de capas, de modo que el computo no cambia. El tokenizador se almacena como el modelo SentencePiece original de Vemana, que llama.cpp segmenta de forma identica.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos remiten a la model card de Vemana-Base. La validacion de la conversion incluye tokenizacion identica en 40 de 40 paginas de Wikipedia en telugu, perplejidad practicamente identica entre original, F16 y Q8_0, y continuaciones greedy identicas en F16 para los cuatro prompts de prueba y en Q8_0 para tres de cuatro.

## Capacidades

- Generacion y continuacion de texto en telugu.
- Prediccion de siguiente token sobre prompts en escritura telugu.
- Ejecucion local en CPU mediante llama.cpp y en navegador mediante WebAssembly con wllama.
- Inferencia completamente offline sin salida de datos del dispositivo en el caso del navegador.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No soporta modo thinking, vision ni audio.
- No sigue instrucciones (es un modelo base sin ajuste por instrucciones).
- No dispone de ajuste de seguridad.

## Casos de uso

- Continuacion de texto telugu en edicion y redaccion asistida: dado un parrafo inicial en telugu, el modelo genera continuaciones coherentes a nivel de frase, util para borradores o para sugerir texto en herramientas de escritura.
- Prototipado de investigacion linguistica: al ser un modelo entrenado desde cero y pequeno, sirve para estudiar el comportamiento de modelos en telugu con recursos minimos y para comparar curvas de perplejidad frente a modelos multilingues.
- Demostraciones en navegador sin backend: con wllama y el archivo Q8_0 se puede publicar una pagina estatica que genere texto telugu en el cliente, util para demos educativas y para escenarios con requisitos de privacidad.
- Generacion de datos sinteticos en telugu para aumento de corpus: el modelo puede producir variaciones de texto que, tras filtrado humano, alimenten tareas de clasificacion o etiquetado en telugu.
- Evaluacion de pipelines de cuantizacion: el par Q8_0/F16 con perplejidades documentadas sirve como caso de referencia reproducible para validar herramientas de conversion y motores de inferencia.
- Educacion sobre modelos de lenguaje: su tamano (297 MB en Q8_0) y su contexto corto permiten ejecutarlo en portatiles modestos y explicar el funcionamiento interno de un transformer sin infraestructura de GPU.
- Inferencia en dispositivos con recursos limitados: integracion en aplicaciones de escritorio o moviles mediante llama.cpp para tareas de continuacion de texto telugu sin conexion.

## Benchmarks y rendimiento

| Metrica | Original (float32) | F16 | Q8_0 |
|---|---|---|---|
| Perplejidad (4.080 tokens) | 15,764 | 15,764 | 15,765 |
| Continuaciones greedy identicas (4 prompts, 40 tokens) | referencia | 4 de 4 | 3 de 4 |

| Comparativa cualitativa | Vemana-Base (278M) | Sarvam-1 (2,5B) |
|---|---|---|
| Paginas sep-oct (metrica del autor) | 0,361 | 0,356 |
| Paginas jul-ago (metrica del autor) | 0,385 | 0,365 |

| Prueba | Vemana-Base | Qwen3.5-0.8B |
|---|---|---|
| Belebele (formas de letra) | en el nivel del azar | 35,6% |
| MILU | en el nivel del azar | 31,1% |

No se han publicado resultados completos de MMLU, HumanEval o GSM8K en la informacion disponible. El autor indica que las pruebas de conocimiento y razonamiento estan en el nivel del azar, como en la mayoria de modelos abiertos por debajo de 1B que probaron.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en Q8_0 (297 MB de pesos) y aproximadamente 0,6 GB en F16 (558 MB), mas overhead de contexto (1.024 tokens).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; tambien funciona en CPU sin GPU.
- Cabe en cualquier GPU consumer moderna (GTX 1050, RTX 3050, RTX 4090) y en Mac con Apple Silicon.
- Despliegue: llama.cpp (`llama-completion`), wllama (WebAssembly en navegador). Ollama y LM Studio no fueron probados por el autor.
- Rendimiento medido: aproximadamente 100 tokens por segundo en un Mac mini con Chromium mediante wllama.
- No se dispone de datos de throughput en GPU ni de latencia en otros entornos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vemana-Base-GGUF | 278M | 1.024 | Telugu | Apache-2.0 | Hugging Face, GGUF |
| Sarvam-1 | 2,5B | no disponible | Indico (incluye telugu) | no disponible | no disponible en la informacion |
| Qwen3.5-0.8B | 0,8B | no disponible | Multilingue | no disponible | no disponible en la informacion |

El autor situa a Sarvam-1 (unas 9 veces mas grande) al mismo nivel que Vemana en las paginas de septiembre-octubre y por delante en las de julio-agosto. Qwen3.5-0.8B supera a Vemana en Belebele y MILU, lo que confirma que el conocimiento y el razonamiento requieren mas parametros o mas datos.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde preguntas ni sigue peticiones; solo continua texto.
- Sin ajuste de seguridad: no hay filtros ni alineamiento de comportamiento.
- Contexto muy corto: 1.024 tokens, tanto en entrenamiento como en inferencia; prompts y salidas deben mantenerse dentro de ese limite.
- Alucinacion documentada: al continuar "తెలుగు భాష" afirmo que el Dia del Idioma Telugu se celebra el 21 de septiembre, cuando es el 29 de agosto.
- Degradacion en generacion larga: un prompt de cuento ("ఒక రోజు ఒక రైతు") deriva en la repeticion de la misma frase sobre un granjero y una vaca con variaciones minimas.
- Conocimiento y razonamiento en el nivel del azar en las pruebas realizadas por el autor.
- Q8_0 no es identico al original: en uno de cuatro prompts greedy la continuacion difiere tras unas palabras por redondeo de 8 bits.
- Un solo idioma: no hay capacidades multilingues.
- La modificacion de metadatos de la capa 0 (marcada como sliding window de 4.096 tokens) es un requisito de llama.cpp para el codigo de Gemma 4; el computo no cambia, pero conviene verificarlo si se usa otro motor.
- Ollama y LM Studio no fueron probados; el soporte en esos entornos no esta garantizado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no ofrece garantias de calidad para produccion en tareas de conocimiento.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/udgamlabs/Vemana-Base-GGUF
- Modelo base: https://huggingface.co/udgamlabs/Vemana-Base
- Pagina del modelo en Udgam Labs: https://udgamlabs.com/models/vemana
- Notas de investigacion: https://udgamlabs.com/research/vemana
- Repositorio con scripts: https://github.com/udgamlabs/vemana
- wllama (llama.cpp en WebAssembly): https://github.com/ngxson/wllama
- Sitio del laboratorio: https://udgamlabs.com
