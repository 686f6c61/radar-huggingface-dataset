# Srija9632/parisima-reader-4b-GGUF

## Resumen

PARISIMA reader 4B es un modelo especializado en extracción de información legal para disputas civiles indias, desarrollado por Srija Malhar (usuario Srija9632) en el marco del Adaptive Intelligence Challenge de Adaption. Se trata de un ajuste LoRA de Qwen3.5-4B entrenado sobre 1.927 filas verificadas, cuyo propósito es convertir el relato de un cliente sobre un litigio civil indio (en inglés, hindi, maratí, tamil, telugu, kannada o bengalí) en un JSON estructurado de expediente. El cálculo del plazo legal no lo realiza el modelo, sino un componente determinista independiente (`reckoner.py`) tras una comprobación de anclaje (`guard.py`).

Esta ficha corresponde a la versión cuantizada en GGUF para ejecución offline con llama.cpp u Ollama, con pesos de 4.205.751.296 parámetros totales y un repositorio de 14,4 GB. Su relevancia radica en que permite procesar cuentas de clientes con privilegio profesional sin salida de datos a la nube, algo crítico en el ámbito legal. Se distribuye bajo licencia Apache-2.0 y soporta siete idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B con adaptador LoRA fusionado en 128 capas; 0 capas en el tower de visión) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de ejecución con `llama-server -c 4096`) |
| Tipos de cuantización | Q4_K_M (2,74 GB), Q8_0 (4,48 GB) |
| Idiomas soportados | en, hi, mr, ta, te, kn, bn |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer de 4.205.751.296 parámetros, sobre el que se aplicó un adaptador LoRA entrenado con 1.927 filas verificadas de cuentas de disputas civiles indias. El adaptador se fusionó posteriormente con el script `offline/merge_adapter.py`, afectando a 128 capas del transformer y a ninguna del tower de visión. La conversión a GGUF se realizó con `convert_hf_to_gguf.py --no-mtp` de llama.cpp (commit `21c8a8b9`) y la cuantización con `llama-quantize`.

El pipeline de inferencia está diseñado en dos fases: el modelo produce un expediente JSON a partir del relato del cliente, y después un componente determinista (`reckoner.py`) calcula el plazo legal, mientras que `guard.py` verifica que el expediente esté anclado al relato original. Esta separación entre generación y cálculo reduce el riesgo de errores en fechas límite. No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Extracción estructurada: convierte el relato de un cliente sobre una disputa civil india en un expediente JSON con campos definidos.
- Cálculo de plazos legales bajo la Limitation Act india, delegado a un componente determinista (`reckoner.py`) tras la generación.
- Comprobación de anclaje (`guard.py`) para verificar que el expediente generado se corresponde con el relato original.
- Soporte multilingüe en siete idiomas: inglés, hindi, maratí, tamil, telugu, kannada y bengalí.
- Ejecución completamente offline con llama.cpp u Ollama, sin envío de datos a servicios externos.
- Modo conversacional (etiqueta `conversational` en los metadatos del Hub).
- Interfaz compatible con endpoints (`endpoints_compatible`).

## Casos de uso

- Evaluación preliminar de disputas civiles en despachos: el modelo transforma el relato del cliente en un expediente JSON estructurado que el abogado puede revisar antes de decidir si el caso es viable, con la ventaja de que la cuenta privilegiada del cliente no sale del equipo local.
- Cálculo asistido de plazos de prescripción: combinando la salida del modelo con `reckoner.py`, un abogado obtiene una fecha límite calculada de forma determinista y verificada por `guard.py`, reduciendo el riesgo de errores manuales en la aplicación de la Limitation Act.
- Atención inicial multilingüe en juzgados o clínicas jurídicas: el modelo admite consultas en hindi, maratí, tamil, telugu, kannada y bengalí, lo que permite atender a clientes que no dominan el inglés sin intermediarios.
- Procesamiento por lotes de expedientes en entornos con recursos limitados: con la cuantización Q4_K_M (2,74 GB) y unos 16 segundos por cuenta en CPU de 4 hilos sin GPU, es viable procesar lotes en equipos modestos.
- Despliegue en instalaciones sin conectividad: despachos o instituciones con requisitos de confidencialidad pueden ejecutar el modelo con Ollama o llama-server en redes aisladas.
- Generación de borradores para revisión humana: el modelo produce una propuesta de expediente y plazo que el abogado valida, sirviendo como herramienta de productividad documental en lugar de asesoramiento automático.
- Investigación y evaluación en NLP jurídico indio: el modelo y el conjunto PARISIMA-Bench (299 cuentas reservadas en 7 idiomas) permiten reproducir y comparar resultados en tareas de extracción legal multilingüe.

## Benchmarks y rendimiento

| Prueba | Q4_K_M en CPU | Modelo a precisión completa |
|---|---|---|
| PARISIMA-Bench, 299 cuentas reservadas en 7 idiomas: último día exacto | 95,7% (286 de 299; intervalo del 95%: 92,7 a 97,4) | 99,7% (298 de 299) |
| Mismas 299 con el guard de anclaje: plazos dados y cuántos correctos | 245 dados, todos 245 correctos, 0 posteriores a la ley | 258 dados, todos 258 correctos |
| Mismas 299: respuestas con último día posterior a la ley (antes del guard) | 7, todas retenidas por el guard | 0 |
| 23 cuentas redactadas a partir de sentencias reales del Tribunal Supremo y de Delhi: veredicto coincide con el tribunal | 10 de 23 | 8 de 23 |
| Mismas 23: último día exacto | 8 de 23 | 4 de 23 |
| Segundos por cuenta, 4 hilos de CPU | aproximadamente 16 | no disponible |

La cuantización a 4 bits supone una pérdida de unos 4 puntos en el benchmark; el guard de anclaje evita que esos errores lleguen a un abogado. En las 23 cuentas reales las diferencias entre ambas precisiones están dentro del ruido estadístico dado el tamaño reducido de la muestra.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el autor reporta ejecución en CPU de 4 hilos con aproximadamente 16 segundos por cuenta.
- Tamaño en disco: 2,74 GB para Q4_K_M y 4,48 GB para Q8_0.
- GPU recomendadas: no disponibles en la información proporcionada; el modelo está pensado para ejecución en CPU.
- Cabe en GPU de consumo: no disponible (no se especifican requisitos de VRAM).
- Opciones de despliegue: llama.cpp (`llama-server -m parisima-reader-4b-Q4_K_M.gguf -c 4096 --port 8080`), Ollama (`ollama create parisima -f Modelfile`) y el script `parisima_offline.py`, que solo requiere la biblioteca estándar de Python.
- Latencia y throughput estimados: aproximadamente 16 segundos por cuenta con 4 hilos de CPU y cuantización Q4_K_M; no se reportan datos para GPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base es Qwen3.5-4B, pero no se han publicado en la información disponible datos de benchmarks de alternativas de la misma categoría (extracción legal multilingüe para el contexto indio) que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PARISIMA reader 4B (GGUF) | 4.205.751.296 | 4096 tokens | Apache-2.0 | Hugging Face (GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio autor advierte de que la salida es un cálculo para que lo revise un abogado, no asesoramiento legal.
- La cuantización Q4_K_M pierde unos 4 puntos de precisión frente al modelo completo (95,7% frente a 99,7% en el último día exacto).
- Antes del guard de anclaje, el modelo Q4_K_M produjo 7 respuestas con un último día posterior al legal en las 299 cuentas de evaluación; el guard las retiene, pero el modelo por sí solo no es fiable en ese aspecto.
- En las 23 cuentas basadas en sentencias reales, el veredicto coincide con el tribunal en 10 de 23 casos (Q4_K_M) y el último día exacto en 8 de 23, lo que indica un rendimiento limitado en casos reales complejos.
- El contexto está limitado a 4096 tokens en el ejemplo de despliegue, lo que puede ser insuficiente para relatos extensos.
- El soporte lingüístico se limita a siete idiomas (en, hi, mr, ta, te, kn, bn); no se documenta cobertura de otras lenguas indias.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación fuera del dominio legal evaluado ni sobre el proceso de entrenamiento (datos, RLHF/DPO).
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el uso legal de las salidas recae en el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Srija9632/parisima-reader-4b-GGUF
- Modelo base: https://huggingface.co/Srija9632/adaption_indian_civil_dispute_extract
- Dataset PARISIMA-Bench: https://huggingface.co/datasets/Srija9632/parisima-bench
- Repositorio GitHub: https://github.com/SrijaMalhar/PARISIMA
- Demo en vivo: https://srijamalhar.github.io/PARISIMA/
- Resultados GGUF: https://github.com/SrijaMalhar/PARISIMA/tree/main/results/gguf
- Resultados en sentencias reales: https://github.com/SrijaMalhar/PARISIMA/blob/main/results/real_judgments.md
- Script de evaluación: https://github.com/SrijaMalhar/PARISIMA/blob/main/eval/gguf_eval.py
- Tag de la versión anterior: https://huggingface.co/Srija9632/parisima-reader-4b-GGUF/tree/v1-reader-1390
