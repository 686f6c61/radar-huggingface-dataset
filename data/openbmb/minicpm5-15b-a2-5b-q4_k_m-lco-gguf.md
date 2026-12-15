# openbmb/MiniCPM5-15B-A2.5B-Q4_K_M-LCO-GGUF

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje disperso de tipo Mixture-of-Experts (MoE) desarrollado por OpenBMB, diseñado específicamente para agentes que se ejecutan en dispositivo (on-device). El modelo combina un total de 15.000 millones de parámetros con solo 2.500 millones activos por token, lo que permite inferencia local en teléfonos y ordenadores personales manteniendo capacidades de razonamiento, código y uso de herramientas. La versión aquí descrita es un repackaging en GGUF con cuantización Q4_K_M y un predictor de expertos integrado, pensado para su uso con llama.cpp-omni.

El modelo destaca por su densidad de capacidad: según la model card, supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parámetros totales, y alcanza nivel de medalla de oro en competiciones de matemáticas (certificación oficial en CMO 2026 con 123/126 y 32 puntos en autoevaluación de IMO 2026). Está orientado a agentes de trabajo y de código, con soporte de tool calling y contexto largo.

La relevancia actual radica en la combinación de un MoE eficiente con entrenamiento específico para prefetch de expertos (native prefetch-routing training), que mejora la precisión de predicción de expertos en torno a un 11 % y permite velocidades de decodificación de 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria, o 30 tokens/s con unos 3 GB de uso de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, serie MiniCPM5 |
| Parámetros totales | 15B (metadatos del Hub: 9.637.124.320 pesos en el archivo GGUF) |
| Parámetros activos | 2.5B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (esta versión); existe también Q3_gud-LCO-GGUF y GGUF estándar |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repackaging LCO para llama.cpp-omni); el modelo base en safetensors |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B es un transformer de tipo Mixture-of-Experts con 15.000 millones de parámetros totales y 2.500 millones activos por token. La innovación principal es el entrenamiento nativo de prefetch-routing (native prefetch-routing training), construido sobre LES 1.0, que mejora la precisión de predicción del siguiente experto en aproximadamente un 11 % de media. Esta capacidad se materializa en el archivo GGUF mediante un pequeño predictor entrenado empaquetado dentro del propio fichero, que ayuda a precargar los expertos siguientes.

Los datos de entrenamiento provienen de los conjuntos UltraData de OpenBMB: Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets específicos de SFT de agentes y de RL indica fases de ajuste supervisado y aprendizaje por refuerzo orientadas a comportamiento agéntico y uso de herramientas. El número exacto de tokens de entrenamiento no está disponible en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento general, con especial énfasis en razonamiento matemático de alto nivel (nivel de medalla de oro en CMO 2026 e IMO 2026 según autoevaluación).
- Generación de código y capacidades de agente de código.
- Soporte de tool calling / function calling.
- Capacidades de agente multi-paso (work-agent y coding-agent), compatible con harnesses como Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Capacidades multilingües limitadas a inglés y chino.
- Inferencia en dispositivo con modos de ahorro de memoria (streaming de expertos con caché en memoria) y modo rápido (memory-mapping del archivo completo).
- Predictor de expertos integrado para prefetch en el archivo GGUF LCO.
- No se mencionan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Agentes de código locales: el modelo puede integrarse en harnesses de agente de código (Codex, Claude Code) para asistir en tareas de programación sin enviar código privado a la nube, gracias a su soporte de tool calling y su ejecución on-device.
- Asistente personal en teléfono: con unos 3 GB de memoria y 30 tokens/s en un iPhone 18 Pro Max, puede gestionar conversaciones multi-turno y tareas de agente manteniendo los datos privados en el dispositivo.
- Razonamiento matemático asistido: su certificación de medalla de oro en CMO 2026 lo hace adecuado para tutoría o resolución de problemas matemáticos complejos en local.
- Automatización de tareas de trabajo en PC: como work-agent en MacBooks con al menos 16 GB de memoria, puede ejecutar flujos multi-paso con llamadas a herramientas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, encaja en escenarios regulados donde no se permite enviar datos a servicios externos.
- Prototipado rápido de agentes con llama.cpp-omni: el modo memory-mapping permite iterar en dispositivos con RAM suficiente sin infraestructura de servidor.
- Evaluación de modelos MoE eficientes en investigación: útil para estudiar técnicas de prefetch-routing y cuantización Q4_K_M en arquitecturas dispersas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| AA-Index | 11 | Primero entre modelos de menos de 20B según la model card |
| CMO 2026 (finales) | 123 / 126 | Certificación oficial de medalla de oro |
| IMO 2026 (autoevaluación) | 32 | Por encima del corte de medalla de oro (29) |
| Decodificación en iPhone 18 Pro Max | 52 tokens/s | Sin restricciones de memoria |
| Decodificación en iPhone 18 Pro Max | 30 tokens/s | Con ~3 GB de uso de memoria |
| Mejora de precisión de prefetch de expertos | ~11 % | Frente a LES 1.0 |

La model card afirma que el modelo supera a Qwen3.6-35B-A3B en capacidad global con menos de la mitad de parámetros totales. No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M ocupa 9,2 GB; se recomienda un dispositivo con al menos 16 GB de memoria (por ejemplo, MacBooks) para el modo rápido.
- Modo memory saver: streaming de expertos desde almacenamiento con una caché pequeña en memoria, apto para teléfonos con RAM limitada (unos 3 GB de uso en iPhone 18 Pro Max).
- Modo fastest: memory-mapping del archivo completo, requiere RAM libre suficiente para mantener el fichero.
- GPU recomendadas: no se especifican GPU de escritorio en la información; el enfoque es on-device (teléfonos y PCs). Para el modelo base en precisión completa se requiere hardware de mayor capacidad, no detallado.
- Opciones de despliegue: llama.cpp-omni (obligatorio para este archivo LCO); no es cargable con llama.cpp estándar. Para llama.cpp estándar debe usarse MiniCPM5-15B-A2.5B-GGUF.
- Latencia y throughput: 52 tokens/s sin restricción de memoria y 30 tokens/s con ~3 GB en iPhone 18 Pro Max.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B | 15B / 2.5B | no disponible | AA-Index 11; CMO 123/126; IMO 32 (auto) | Apache 2.0 | Hugging Face, GGUF LCO y estándar |
| Qwen3.6-35B-A3B | 35B / 3B | no disponible | Inferior en capacidad global según la model card | no disponible | no disponible |
| Qwen3.5-35B-A3B | 35B / 3B | no disponible | Comparado en el radar de capacidades | no disponible | no disponible |
| Gemma-4-26B-A4B-it | 26B / 4B | no disponible | Comparado en el radar de capacidades | no disponible | no disponible |
| LFM2.5-24B-A2B | 24B / 2B | no disponible | Comparado en el radar de capacidades | no disponible | no disponible |
| Nemotron-Lightning-30B-A3B | 30B / 3B | no disponible | Comparado en el radar de capacidades | no disponible | no disponible |

Los modelos comparados aparecen en el radar de capacidades de la model card, pero no se proporcionan sus cifras detalladas ni sus licencias en la información disponible.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- Este archivo GGUF LCO requiere llama.cpp-omni y no puede cargarse con llama.cpp estándar; para ello debe usarse la variante MiniCPM5-15B-A2.5B-GGUF.
- La cuantización Q4_K_M introduce pérdida de calidad frente al modelo en precisión completa; la model card recomienda el modelo full-precision para máxima calidad.
- Los resultados de IMO 2026 son una autoevaluación del propio autor, no una certificación oficial como en CMO 2026.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de sesgo en la información disponible.
- La longitud de contexto no está especificada en la información proporcionada, aunque el modelo está etiquetado como long-context.
- Para dispositivos con memoria muy limitada (como iPhones), la model card sugiere la versión Q3_gud-LCO-GGUF en lugar de esta Q4_K_M.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets UltraData asociados.

## Enlaces

- Hugging Face (este archivo): https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Q4_K_M-LCO-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF estándar: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Versión Q3_gud-LCO-GGUF: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Q3_gud-LCO-GGUF
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- llama.cpp-omni: https://github.com/tc-mb/llama.cpp-omni
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- arXiv 2602.09003: https://arxiv.org/abs/2602.09003
- UltraData: https://openbmb.cn/ultradata/
- MiniCPM Wiki (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
