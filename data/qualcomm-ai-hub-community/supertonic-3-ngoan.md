# qualcomm-ai-hub-community/supertonic-3-ngoan

## Resumen

Supertonic-3-ngoan es una receta de despliegue para Qualcomm AI Hub del modelo de síntesis de voz Supertonic-3 (Supertone/supertonic-3), un sistema text-to-speech multilingüe basado en flow matching que cubre vietnamita, inglés y coreano. El repositorio no contiene un modelo entrenado desde cero, sino la implementación adaptada para compilar y ejecutar el subgrafo del vector_estimator de 8 pasos sobre la NPU Hexagon HTP de los SoC Snapdragon, con pesos en FP16 y formas estáticas.

El interés técnico reside en la optimización para inferencia en dispositivo: el subgrafo del vector_estimator representa aproximadamente el 95% del tiempo de síntesis en CPU, y la receta consigue compilar las 871 capas a la NPU en FP16 mediante QAIRT 2.50, usando buckets de forma estática (64, 64) y (192, 192) con zero-padding enmascarado por las entradas nativas text_mask y latent_mask. Según las mediciones del autor en Qualcomm AI Hub y en dispositivos Snapdragon 8 Gen 3 y 8 Elite Gen 5, la descarga a NPU reduce el RTF entre 2,7x y 3,9x con una SNR numérica de 59,6-59,7 dB frente a FP32 en CPU.

Es relevante para desarrolladores que necesitan TTS de baja latencia en Android sin depender de la nube, y para quienes evalúan el ecosistema Qualcomm AI Hub Models como vía de despliegue. No se dispone de información sobre el número de parámetros, la longitud de contexto ni los datos de entrenamiento del modelo original en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching para text-to-speech (subgrafo vector_estimator de 8 pasos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 en NPU; FP32 como referencia en CPU; otras no disponibles |
| Idiomas soportados | vietnamita, ingles, coreano |
| Licencia | creativeml-openrail-m |
| Formato de pesos | PyTorch; exportable a TFLite, ONNX Runtime y Qualcomm AI Engine Direct |

## Arquitectura y entrenamiento

El modelo subyacente es Supertonic-3, un sistema TTS multilingüe basado en flow matching. La receta de Qualcomm AI Hub se centra en el subgrafo del vector_estimator, que ejecuta 8 pasos de integración y concentra aproximadamente el 95% del coste de síntesis en CPU. La compilación a Hexagon HTP se realiza en FP16 con QAIRT 2.50, empleando formas estáticas en buckets de (64, 64) y (192, 192) y zero-padding enmascarado mediante text_mask y latent_mask, lo que permite cubrir las 871 capas del subgrafo sin ramificaciones dinámicas.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones de decodificación del modelo original en la documentación proporcionada. La innovación documentada es de despliegue: la conversión del grafo a un formato estático compatible con la NPU y la verificación de fidelidad numérica mediante SNR frente a la referencia FP32.

## Capacidades

- Síntesis de voz multilingüe en vietnamita, inglés y coreano.
- Generación de audio a partir de texto mediante flow matching con 8 pasos de integración.
- Ejecución en dispositivo sobre NPU Hexagon HTP en FP16, con reducción de RTF de 2,7x a 3,9x frente a CPU.
- Exportación a runtimes de borde: TensorFlow Lite, ONNX Runtime y Qualcomm AI Engine Direct.
- Integración con la CLI de Qualcomm AI Hub Models para compilar, perfilar y evaluar en dispositivos Snapdragon reales o alojados.
- Soporte de máscaras nativas (text_mask, latent_mask) para manejar secuencias de longitud variable con formas estáticas.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso

- Lectura de notificaciones y accesibilidad en Android: el modelo puede sintetizar voz en vietnamita, inglés o coreano directamente en la NPU del dispositivo, sin enviar texto a la nube, lo que reduce latencia y preserva la privacidad del usuario.
- Asistentes de voz sin conexión: al ejecutarse sobre Snapdragon 8 Gen 3 o 8 Elite Gen 5 con un RTF reducido entre 2,7x y 3,9x, es adecuado para respuestas habladas en tiempo real en escenarios sin conectividad.
- Traducción hablada en tres idiomas: combinado con un pipeline de traducción, permite generar la locución de salida en el idioma destino en el propio terminal.
- Audiolibros y contenido largo: la síntesis por flow matching con 8 pasos y la máscara de latentes permiten procesar fragmentos de texto de forma secuencial en el dispositivo.
- Evaluación de despliegue en borde: sirve como receta de referencia para medir RTF y SNR en Qualcomm AI Hub Workbench antes de comprometer una arquitectura de producto.
- Prototipado con la CLI: el comando `qai-hub-models demo supertonic_3` permite verificar el pipeline completo de preprocesado, inferencia y postprocesado de audio antes de integrarlo en una aplicación.
- Aplicaciones de aprendizaje de idiomas: la pronunciación en vietnamita, inglés y coreano puede generarse localmente para ejercicios de repetición sin coste de API.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Reduccion de RTF con NPU FP16 frente a CPU | 2,7x a 3,9x |
| SNR numerica frente a FP32 en CPU | 59,6-59,7 dB |
| Capas compiladas a Hexagon HTP | 871/871 |
| Buckets de forma estatica | (64, 64) y (192, 192) |
| Version de QAIRT | 2.50 |
| Dispositivos medidos | Snapdragon 8 Gen 3, Snapdragon 8 Elite Gen 5 |

No se han publicado resultados de benchmarks de calidad de síntesis (MOS, WER, similitud de hablante) en la información disponible.

## Requisitos de hardware

- Inferencia en dispositivo sobre NPU Hexagon HTP de Snapdragon 8 Gen 3 y 8 Elite Gen 5; no se documentan requisitos de VRAM para GPU de escritorio.
- La receta está orientada a Android y a la NPU integrada, no a GPU consumer como RTX 4090 ni a aceleradores de centro de datos como A100 o H100.
- El flujo de trabajo requiere cuenta en Qualcomm AI Hub Workbench y un token de API para compilar, perfilar y evaluar en dispositivos alojados.
- Entorno de ejecución: Python entre 3.10 y 3.14, paquete `qai-hub-models` y QAIRT 2.50 para la compilación a Hexagon.
- Opciones de despliegue: exportación a TensorFlow Lite, ONNX Runtime o Qualcomm AI Engine Direct; la CLI ofrece los comandos `register`, `install`, `demo` y `export`.
- No se dispone de datos de latencia absoluta ni de throughput en muestras por segundo en la información proporcionada; solo se publica la mejora relativa de RTF.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Despliegue en dispositivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supertonic-3-ngoan (esta receta) | TTS flow matching, 8 pasos | vietnamita, ingles, coreano | NPU Hexagon HTP, FP16 | creativeml-openrail-m | Hugging Face y Qualcomm AI Hub |
| Supertone/supertonic-3 | TTS flow matching (implementacion original) | vietnamita, ingles, coreano | No especificado | creativeml-openrail-m | Hugging Face |
| Alternativas TTS de borde | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar parámetros, contexto o calidad con otros modelos TTS de la misma categoría.

## Limitaciones y advertencias

- La ficha describe una receta de despliegue, no un modelo entrenado de forma independiente; el comportamiento final depende del modelo original Supertone/supertonic-3.
- Solo se documentan tres idiomas (vietnamita, inglés y coreano); no hay información sobre cobertura de castellano ni de otras lenguas.
- Los benchmarks publicados miden fidelidad numérica (SNR) y velocidad (RTF), no calidad perceptual de la voz; no se aportan métricas MOS ni WER.
- Las formas estáticas en buckets de (64, 64) y (192, 192) con zero-padding pueden introducir ineficiencias en secuencias muy cortas o muy largas.
- La licencia creativeml-openrail-m incluye restricciones de uso; es necesario revisar los términos del modelo original antes de un despliegue comercial.
- El flujo de compilación y evaluación requiere cuenta y token de Qualcomm AI Hub Workbench, lo que añade una dependencia de servicio externo.
- No se dispone de información sobre sesgos, riesgo de alucinación o comportamiento en dominios especializados del modelo de voz.
- La fecha de creación del repositorio (diciembre de 2026) y la ausencia de descargas o likes indican que se trata de una publicación reciente y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm-ai-hub-community/supertonic-3-ngoan
- Modelo original: https://huggingface.co/Supertone/supertonic-3
- Licencia del modelo original: https://huggingface.co/Supertone/supertonic-3/blob/main/LICENSE
- Qualcomm AI Hub Models (GitHub): https://github.com/quic/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Documentación de Workbench: https://workbench.aihub.qualcomm.com/docs/
- Registro y token de API: https://myaccount.qualcomm.com/signup
- Comunidad Slack de AI Hub: https://aihub.qualcomm.com/community/slack
- Contacto de soporte: mailto:ai-hub-support@qti.qualcomm.com
