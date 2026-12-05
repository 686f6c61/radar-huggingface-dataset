# Phoonnx/vits-hf_community_phcatan9921_piper_tts

## Resumen

El modelo `Phoonnx/vits-hf_community_phcatan9921_piper_tts` es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por el usuario phcatan9921 y empaquetado por Phoonnx para su uso con la librería ONNX `phoonnx`. Convierte texto en vietnamita (`vi-VN`) en audio inteligible, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia MIT.

El modelo resuelve el problema de la síntesis de voz ligera y desplegable en entornos de producción con requisitos modestos de recursos, al estar exportado a formato ONNX. Es relevante para proyectos que necesitan TTS local sin dependencia de servicios en la nube, especialmente en el ecosistema OVOS (Open Voice OS), donde se integra mediante el plugin `ovos-tts-plugin-phoonnx`.

Cabe destacar que este repositorio ha sido sustituido por una versión posterior: el autor indica que la voz fue reentrenada sobre los modelos base Piper 1.5 y que el reemplazo es `Phoonnx/vits-vi_vn-vais1000-espeak-v2`. Por tanto, se trata de un artefacto heredado, útil para reproducibilidad pero no recomendado para nuevos despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX) |
| Idiomas soportados | vietnamita (`vi-VN`) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por alineamiento monotónico y un decodificador generativo adversario (GAN) con un discriminador multiperiodo. El modelo genera directamente la forma de onda a partir de fonemas, sin necesidad de un vocoder separado. En este caso, la entrada de texto se procesa mediante espeak-ng para obtener fonemas en alfabeto IPA, que alimentan al modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino adicional. La model card indica que la voz fue reentrenada por el autor original sobre los modelos base Piper 1.5, pero no detalla los datos empleados. El empaquetado por parte de Phoonnx consiste en la exportación a ONNX y la integración con la librería `phoonnx` y el normalizador de texto `scriptconv`.

## Capacidades

- Síntesis de voz a partir de texto en vietnamita (`vi-VN`), con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Integración con la librería Python `phoonnx` para carga y síntesis programática.
- Soporte en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecución en navegador a través de `phoonnx.js` (proyecto relacionado), con demo en vivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales en vietnamita: el modelo puede integrarse en OVOS para dotar de voz a asistentes domésticos sin conexión a internet, gracias a su formato ONNX y su reducido tamaño (0,1 GB).
- Lectura de textos en aplicaciones de accesibilidad: se puede usar para convertir artículos o notificaciones en audio para usuarios con discapacidad visual, con latencia baja al ejecutarse en CPU.
- Generación de audiolibros o contenido narrado en vietnamita: la síntesis por frases permite procesar textos largos por segmentos y concatenar los WAV resultantes.
- Pruebas de integración continua en pipelines de TTS: al ser un modelo pequeño y determinista, es adecuado para tests automatizados de sistemas de voz que necesitan una voz de referencia en vietnamita.
- Prototipado de interfaces conversacionales: desarrolladores que construyen chatbots de voz en vietnamita pueden usar este modelo para validar la experiencia de usuario antes de invertir en voces comerciales.
- Investigación en síntesis de voz: sirve como línea base reproducible para comparar con modelos VITS posteriores (como la versión v2) o con otros sistemas TTS en vietnamita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de un modelo ONNX de 0,1 GB, es probable que quepa en menos de 1 GB de memoria, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime, por lo que no requiere GPU dedicada.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1 GB de VRAM, aunque no se especifica.
- Opciones de despliegue: `phoonnx` (Python), `ovos-tts-plugin-phoonnx` (OVOS), `phoonnx.js` (navegador). No se mencionan vLLM, llama.cpp ni TGI, que no aplican a modelos TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/vits-hf_community_phcatan9921_piper_tts | VITS | vi-VN | 0,1 GB | MIT | ONNX | Hugging Face |
| Phoonnx/vits-vi_vn-vais1000-espeak-v2 | VITS | vi-VN | no disponible | no disponible | ONNX | Hugging Face (reemplazo directo) |
| Piper 1.5 base (upstream) | VITS | multiidioma | no disponible | MIT (según upstream) | ONNX | Hugging Face / Piper |

La comparativa se limita a las alternativas mencionadas en la model card; no se dispone de datos de rendimiento comparativo (MOS, latencia) para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo obsoleto: el autor indica explícitamente que este repositorio ha sido reemplazado por `Phoonnx/vits-vi_vn-vais1000-espeak-v2`; no se recomienda para nuevos proyectos.
- Dependencia de espeak-ng: la calidad de la síntesis depende de la correcta instalación de espeak-ng; el port espyak puede producir errores de pronunciación en algunas palabras, según advierte la model card.
- Idioma único: solo soporta vietnamita (`vi-VN`); no es multilingüe.
- Sin datos de sesgos: no se ha publicado información sobre sesgos de género, acento o dialecto en la voz generada.
- Riesgo de alucinación acústica: como todo modelo generativo de audio, puede producir artefactos o pronunciaciones incorrectas en textos fuera de dominio.
- Licencia MIT: permite uso comercial, pero se recomienda verificar la licencia del upstream (`phcatan9921/piper_tts`) y de los datos de entrenamiento originales, no detallados.
- Sin benchmarks: no hay métricas objetivas (MOS, WER) publicadas que permitan evaluar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_phcatan9921_piper_tts
- Upstream: https://huggingface.co/phcatan9921/piper_tts
- Reemplazo: https://huggingface.co/Phoonnx/vits-vi_vn-vais1000-espeak-v2
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
