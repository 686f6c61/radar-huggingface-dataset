# TLGI-Company/vereda-ia-essencial-gemma-4-E2B-texto

## Resumen

VEREDA IA Essencial es un reempaquetado del modelo Gemma 4 E2B instruido de Google DeepMind en el que se han eliminado las partes de audio y visión, conservando únicamente los pesos de texto en formato LiteRT-LM. Lo distribuye TLGI-Company como el archivo que su aplicación Vereda descarga para funcionar sin conexión en dispositivos Android. El trabajo de extracción se realizó con el método público Forge-E4B-p de robinkrystufek, sin entrenamiento adicional, sin recuantización y sin cambios en los pesos de texto.

El modelo deriva de `litert-community/gemma-4-E2B-it-litert-lm` (revisión `6e5c4f1e`), que a su vez es la conversión oficial a LiteRT-LM de `google/gemma-4-E2B-it`. El archivo resultante ocupa 2.155.200.512 bytes (aproximadamente 2,15 GB) e incluye el borrador MTP (*multi-token prediction*), lo que permite decodificación especulativa en el runtime LiteRT-LM. Su relevancia es la de un artefacto de despliegue concreto para inferencia textual en el propio dispositivo, con licencia Apache 2.0 y verificación mediante SHA-256.

Al tratarse de una redistribución no oficial, no está afiliada ni respaldada por Google, y la model card advierte explícitamente de que el modelo puede cometer errores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B), pesos solo de texto; decodificacion especulativa con borrador MTP incluido |
| Parametros totales | No disponible en la informacion proporcionada (la nomenclatura E2B sugiere aproximadamente 2.000 millones efectivos, pero no se confirma) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card indica expresamente que no hubo recuantizacion y que los pesos de texto no se modificaron) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 (LiteRT-LM y Gemma 4: Apache 2.0; metodo Forge-E4B-p: MIT) |
| Formato de pesos | LiteRT-LM (`.litertlm`), 2.155.200.512 bytes, SHA-256 `767e1df7a1cb1a8f5e8cbbe5d66641d1ed5560726ca5c04f7f1f7ae603b689f6` |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Gemma 4 en su variante E2B, orientada a ejecución en dispositivo. Este paquete concreto conserva solo el componente de texto: se han extraído los módulos de audio y visión del archivo oficial `litert-community/gemma-4-E2B-it-litert-lm`. El proceso de reempaquetado siguió el método público Forge-E4B-p de robinkrystufek (licencia MIT), documentado en el archivo `NOTICE` del repositorio.

No hubo entrenamiento adicional, ni ajuste fino, ni recuantización: los pesos de texto son idénticos a los del archivo oficial LiteRT-LM de Google, con revisión `6e5c4f1e`. Se mantiene el borrador MTP, que permite decodificación especulativa dentro del runtime LiteRT-LM. Los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO u otras etapas de alineamiento) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en formato LiteRT-LM listo para ejecución en dispositivo.
- Inferencia totalmente sin conexión en Android mediante el runtime LiteRT-LM que utiliza la aplicación Vereda.
- Decodificación especulativa mediante el borrador MTP conservado en el paquete.
- Capacidad de seguir instrucciones heredada de la variante *instruction-tuned* (`gemma-4-E2B-it`) del modelo base.
- Sin capacidades multimodales: audio y visión se han eliminado del paquete.
- Soporte de *tool calling* / *function calling*: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multipaso: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Aplicación móvil sin conexión: es el uso declarado del propio autor, la app Vereda de TLGI-Company descarga este archivo para ofrecer generación de texto en el teléfono sin dependencia de red; el formato LiteRT-LM está pensado para ese entorno.
- Asistente de accesibilidad o productividad sin datos en la nube: al ejecutarse localmente, el texto del usuario no sale del dispositivo, lo que encaja en escenarios con requisitos de privacidad estrictos.
- Funcionalidades de texto en aplicaciones Android con conectividad intermitente: al no requerir red, mantiene la funcionalidad en entornos con cobertura limitada o en modo avión.
- Despliegue con verificación de integridad: el repositorio publica SHA-256 y `SHA256SUMS`, lo que permite automatizar comprobaciones de integridad en pipelines de distribución de la app o de empaquetado.
- Prototipado de aplicaciones on-device: sirve como base para probar la familia Gemma 4 en el runtime LiteRT-LM con un artefacto de tamaño reducido y licencia permisiva.
- Base para reempaquetados adicionales: al depender de un método público documentado (Forge-E4B-p, MIT) y de código Apache 2.0, otros equipos pueden reproducir el proceso de extracción de la parte textual con fines de estudio o auditoría técnica.
- Escenarios que no necesitan visión ni audio: aplicaciones de texto puro (resúmenes, borradores, asistencia en la redacción) pueden optar por este paquete más ligero en lugar del modelo multimodal completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del archivo de pesos: 2.155.200.512 bytes (aproximadamente 2,15 GB) en formato `.litertlm`. La VRAM/RAM necesaria para inferencia no está detallada en la información proporcionada.
- Destino de ejecución: dispositivos Android (etiqueta `on-device` y `android`), ejecutados con el runtime LiteRT-LM.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: LiteRT-LM (formato nativo del paquete). Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no se mencionan como compatibles en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| VEREDA IA Essencial (Gemma 4 E2B, solo texto) | LiteRT-LM (`.litertlm`) | No disponible | No disponible | No (audio y vision eliminados) | Apache 2.0 + MIT (metodo) | Hugging Face, repositorio de TLGI-Company |
| `litert-community/gemma-4-E2B-it-litert-lm` | LiteRT-LM | No disponible | No disponible | Si (incluye audio y vision) | Apache 2.0 | Hugging Face, litert-community |
| `google/gemma-4-E2B-it` | No disponible en la informacion | No disponible | No disponible | Si | No disponible en la informacion | Hugging Face, google |

En la información disponible no se enumeran alternativas de otros fabricantes de la misma categoría (modelos de aproximadamente 2.000 millones de parámetros para dispositivo), por lo que la comparativa se limita a los artefactos de la propia familia Gemma 4 E2B.

## Limitaciones y advertencias

- Redistribución no oficial: la model card indica que no está afiliada ni respaldada por Google. Para producción conviene revisar el archivo `NOTICE` y documentar la trazabilidad al archivo oficial.
- Riesgo de alucinación: la propia tarjeta advierte de que el modelo puede cometer errores y que su salida debe verificarse.
- Sin multimodalidad: al eliminar audio y visión, no puede resolver tareas de imagen ni de voz; cualquier aplicación que las necesite debe usar el paquete oficial completo.
- Idiomas soportados no disponibles: la información no especifica la cobertura lingüística, lo que supone un riesgo si se pretende usar en producción en un idioma concreto sin evaluarlo antes.
- Longitud de contexto no disponible: no se publicado dato alguno de ventana de contexto en el repositorio.
- Licencias: Gemma 4 y LiteRT-LM se declaran bajo Apache 2.0 y el método Forge-E4B-p bajo MIT. Aunque la etiqueta del repositorio es `apache-2.0`, conviene comprobar los términos reales del modelo original `google/gemma-4-E2B-it` antes de un uso comercial, dado que la información proporcionada no incluye su ficha.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso ni de validación por terceros.
- Compatibilidad de runtimes limitada al más probable LiteRT-LM: no se documenta exportación a GGUF ni soporte en servidores de inferencia convencionales.
- Datos ausentes de rendimiento: sin benchmarks, sin datos de latencia y sin requisitos de memoria verificables, la evaluación en el dispositivo objetivo debe hacerse mediante pruebas propias.

## Enlaces

- Repositorio del modelo: https://huggingface.co/TLGI-Company/vereda-ia-essencial-gemma-4-E2B-texto
- Modelo base LiteRT-LM: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- Método Forge-E4B-p (robinkrystufek, MIT): no se proporciona URL en la información disponible.
