# Xylolabs/gemma-4-E2B-it-tt-model

## Resumen

`Xylolabs/gemma-4-E2B-it-tt-model` es un paquete de despliegue (bundle) publicado por Xylolabs que permite servir el modelo de chat `google/gemma-4-E2B-it` en un único chip Tenstorrent Blackhole mediante un servidor HTTP compatible con el flujo de `tt-model`. No se trata de un modelo nuevo entrenado desde cero: es una adaptación de inferencia que carga los pesos en formato `bfp8-packed/` procedentes de otra réplica del proyecto (`Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix`) y expone un endpoint de generación de texto siguiendo la plantilla de chat de Gemma.

Su relevancia es fundamentalmente de infraestructura: demuestra la ejecución de un modelo Gemma de la familia E2B sobre aceleradores específicos de Tenstorrent con un flujo reproducible (instalación, descarga, servicio y verificación mediante `tt-model`). La model card está dirigida a usuarios técnicos con Linux x86-64 y hardware Blackhole, e incluye una actualización el 2026-12-27 que corrige el formato de resultados de herramientas y mejora los mensajes de error.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de `google/gemma-4-E2B-it`; no se detalla en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos en `bfp8` (block floating point 8 bits, formato `bfp8-packed/`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete específico para Tenstorrent (`bfp8-packed/`), no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo subyacente corresponde a `google/gemma-4-E2B-it`, un modelo de la familia Gemma de Google con etiqueta de instrucción. La model card de este paquete no describe la arquitectura interna, el número de parámetros ni el proceso de entrenamiento del modelo base; toda la información disponible se refiere al pipeline de despliegue. El paquete adapta los pesos al formato `bfp8-packed/`, una representación bloqueada de 8 bits que reducen el ancho de banda de memoria en el acelerador Blackhole.

Además de los pesos, el bundle incluye utilidades de inferencia y servicio: `tensix-runner` y `tensix-kernels` (con commits fijados en `install.sh`), junto con la herramienta `tt-model` del repositorio `tenstorrent/tt-model-manager` para descargar, servir y comprobar el modelo. No se han documentado fases de RLHF ni DPO específicas en la información proporcionada.

## Capacidades

- Generación de texto mediante chat completions con la plantilla de Gemma.
- Respuesta a preguntas de cálculo y razonamiento (la propia model card propone como prueba `"What is 17 * 24?"`).
- Soporte de tool calling mediante formato de resultados de herramientas en el formato propio del modelo (según el changelog de la versión del 2026-12-27, que corrige este aspecto).
- Endpoint HTTP compatible con la firma de mensajes de un cliente OpenAI en el servicio levantado por `tt-model serve`.
- Ejecución en un único chip Tenstorrent Blackhole (también etiquetado como P150 y Quietbox2 por los tags del bundle).
- No se documentan capacidades multimodales, de audio, de visión ni modo "thinking" en la información disponible.

## Casos de uso

- Servicio de chat local en un dispositivo Blackhole: desplegar un asistente conversacional en un equipo con un chip Tenstorrent usando `tt-model serve --port 20000`, permitiendo a un cliente local consumir el endpoint sin GPU convencional.
- Prototipado de agentes de código: dada la orientación del bundle a "agentes de código", un desarrollador puede apuntar su CLI de agente a la ruta HTTP local y seguir el flujo de tool calling cuando la tarea se resuelve en la placa.
- Evaluación de la portabilidad de Gemma E2B en silicio alternativo: comparar la calidad de respuestas del modelo en Blackhole frente a la de una implementación GPU convencional, útil para investigadores que evalúan runtimes alternativos.
- Pruebas de integración en entornos Linux x86-64 con Blackhole: el flujo `install.sh` + `tt-model pull --with-weights` + `tt-model serve` + `tt-model check` es un patrón reproducible para pruebas de CI que validen la cadena de inferencia.
- Verificación de cálculo y preguntas cerradas: usar `tt-model check --no-tools "..."` para comprobar que el pipeline responde correctamente a inputs deterministas de aritmética sencilla antes de exponer el servicio a producción.
- Servicio de texto para prototipos en investigación con licencia permisiva: al estar bajo Apache-2.0 tanto el código del bundle como los pesos, es apto para experimentación comercial en entornos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole (tags del bundle identifican P150 y Quietbox2).
- Sistema operativo Linux x86-64.
- Software previo instalado por `install.sh`: TT-NN 0.83.0 y SFPI 7.96.0.
- VRAM estimada para inferencia en GPU convencional: no aplica en este bundle; no se documenta cuantificación estándar ni tamaño de pesos numérico.
- Instalación y gestión mediante `tt-model` (`tt-model-manager` de Tenstorrent):
  - `tt-model pull Xylolabs/gemma-4-E2B-it-tt-model --with-weights`
  - `tt-model serve Xylolabs/gemma-4-E2B-it-tt-model --port 20000`
  - `tt-model check --no-tools "What is 17 * 24?"`
- Dependencias de ejecución: `XylolabsInc/tensix-runner` y `XylolabsInc/tensix-kernels`, con commits fijados en `install.sh`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Despliegue |
|---|---|---|---|---|---|
| `Xylolabs/gemma-4-E2B-it-tt-model` | Bundle de despliegue de Gemma 4 E2B-it en Blackhole | No disponible | No disponible | Apache-2.0 | `tt-model` en Tenstorrent Blackhole |
| `google/gemma-4-E2B-it` (modelo base) | Modelo de chat de Google | No disponible | No disponible | No disponible en la información del bundle | ecosistema estándar de Transformers; no documentado aquí |
| `Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix` | Bundle de pesos `bfp8-packed/` para Tensix | No disponible | No disponible | Apache-2.0 | Repositorio de pesos que acompaña a esta adaptación |

No se han incluido otros modelos comparables porque la información proporcionada no detalla arquitectura ni métricas de rendimiento de los Gemma 4 E2B.

## Limitaciones y advertencias

- El bundle está diseñado específicamente para Tenstorrent Blackhole y Linux x86-64; no es portable a GPU sin re-empaquetar pesos y kernels.
- No está cuantizado en formatos estándar (GGUF, safetensors empaquetado) que permitan `llama.cpp`, Ollama, vLLM o TGI; solo es utilizable a través de `tt-model`.
- No se han publicado parámetros totales, longitud de contexto ni idiomas soportados en la model card, lo que impide dimensionar el servicio o validar límites de ventana.
- Riesgo de alucinación: el modelo base no está documentado aquí, pero como modelo generativo de chat es susceptible a errores factuales; no se han aportado evaluaciones que lo descarten.
- Uso comercial: el código del bundle y los pesos se publican bajo Apache-2.0, pero el bundle enlaza además a otro repositorio del mismo autor; conviene verificar su licencia y las de los modelos base antes de producción.
- Es un proyecto comunitario independiente, sin afiliación ni respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La versión actualizada el 2026-12-27 introduce cambios en el formato de tool results y mensajes de error; hay que revisar la compatibilidad con clientes existentes que envíen peticiones en el formato antiguo.
- El download count del modelo es 0 y el número de likes es 0 en el momento de consulta, lo que refleja el carácter reciente del bundle y la ausencia de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-tt-model
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Pesos `bfp8-packed/`: https://huggingface.co/Xylolabs/gemma-4-E2B-it-Tenstorrent-Tensix/tree/edba1876f0c7003ab7952e1f74763d2d55cb7c7b/bfp8-packed
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio `tensix-bfp-gptq` (assets de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
