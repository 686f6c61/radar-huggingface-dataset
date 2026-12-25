# OpenDriveLab/Compass-1

## Resumen

Compass 1 es un modelo de vision-language-navigation orientado a robotica desarrollado por OpenDriveLab, obtenido mediante ajuste fino del modelo base NVIDIA Cosmos3-Edge. Se distribuye a traves de Hugging Face como un directorio de inferencia completo (pesos, ficheros de preprocesado y autoencoder de video congelado) que se sirve mediante un servidor WebSocket del repositorio oficial de Compass.

El modelo resuelve la tarea de navegacion guiada por vision y lenguaje: recibe observaciones visuales y produce acciones y senales de parada en un protocolo separado de mensajes de accion y stop. Con aproximadamente 3.859 millones de parametros y un tamano de repositorio de 9,1 GB en formato safetensors, esta pensado para integrarse en bucles de control robotico de bajo nivel y no como un LLM generativo de proposito general.

Es relevante porque parte de la pila de Cosmos3-Edge de NVIDIA (configuracion, tokenizer, chat template y autoencoder de video congelado) y anade la capa de control especifica de navegacion de OpenDriveLab, con un flujo de despliegue reproducible basado en `uv`. La informacion publicada no detalla datos de entrenamiento, benchmarks ni licencia del ajuste fino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de NVIDIA Cosmos3-Edge (tipo cosmos3_edge); vision-language-navigation con autoencoder de video congelado |
| Parametros totales | 3.858.999.728 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el ajuste fino; los materiales de NVIDIA se distribuyen bajo OpenMDW License Agreement, version 1.1 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

Compass 1 se construye por ajuste fino sobre la instantanea `nvidia/Cosmos3-Edge` (commit `f54bf134c1cc77a2decd8f7c1bf1dcf6332b90ac`). Hereda de ese snapshot la configuracion, el tokenizer, el chat template, los ficheros de preprocesado y un autoencoder de video congelado, que se incluye en el directorio de descarga bajo `vae/`. El tag `cosmos3_edge` y el pipeline `robotics` identifican la familia arquitectonica, pero la informacion disponible no describe el tipo exacto de bloque (transformer denso, MoE o hibrido) ni el numero de capas o dimensiones ocultas.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. La model card indica exclusivamente que el directorio contiene los pesos de inferencia y los ficheros de preprocesado, y que no hace falta descargar por separado el modelo base para inferir.

## Capacidades

- Vision-language-navigation: recibe observaciones visuales y las traduce en acciones de navegacion.
- Protocolo de control por WebSocket: el servidor expone un formato de observacion y mensajes diferenciados de accion y de parada (`stop`).
- Inferencia autocontenida: incluye autoencoder de video congelado en `vae/`, sin necesidad de descargar el modelo base.
- Servidor listo para ejecucion: `python -m compass.server --checkpoint models/Compass-1`, con escucha en el puerto 5811.
- Generacion de texto, razonamiento general, codigo, matematicas, tool calling, agentes multistep, multilingue, thinking mode, vision generativa o audio: no disponible segun la informacion publicada.

## Casos de uso

- Navegacion autonoma en interiores: el modelo consume observaciones visuales y emite acciones y senales de parada, por lo que encaja en un bucle cerrado de control donde el cliente envia observaciones por WebSocket y recibe ordenes de movimiento.
- Integracion en simuladores de robotica: al servirse en el puerto 5811 con un protocolo documentado, permite conectar un simulador como cliente y evaluar politicas de navegacion sin reentrenar.
- Prototipado rapido de politicas de navegacion visual: el despliegue se reduce a `uv sync --locked` y `uv run python -m compass.server`, lo que facilita pruebas de concepto en entornos de investigacion.
- Plataformas moviles con computo limitado: con ~3,86 mil millones de parametros y 9,1 GB de repositorio, es viable en GPU de gama alta de consumo, adecuado para robots con equipo embarcado moderado.
- Recoleccion de datos y evaluacion de trayectorias: el mensaje de parada separado permite registrar episodios completos (observacion, accion, stop) para analizar el comportamiento de la politica.
- Investigacion en conduccion y navegacion asistida: el origen en OpenDriveLab y el ajuste sobre Cosmos3-Edge lo orientan a experimentos de navegacion guiada por lenguaje en entornos de conduccion y robotica movil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia por tamano, con ~3,86 mil millones de parametros en safetensors (16 bits) el peso ronda los 7,7 GB, a lo que se suma el autoencoder de video; en cuantizacion de 8 bits se situaria en torno a 4 GB y en 4 bits en torno a 2 GB, estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible. Por volumen de pesos, encaja en GPU de gama alta de consumo y en aceleradores de datacenter (A100, H100) sin problema de memoria.
- GPU de consumo: previsiblemente cabe en tarjetas con 8-16 GB de VRAM, aunque el autor no publica requisitos.
- Opciones de despliegue: servidor WebSocket propio del repositorio de Compass (`compass.server`, puerto 5811); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Compass 1 (OpenDriveLab) | 3.858.999.728 | no disponible | Vision-language-navigation robotica | no disponible (componentes NVIDIA bajo OpenMDW 1.1) | Hugging Face + repo GitHub |
| NVIDIA Cosmos3-Edge | no disponible | no disponible | Modelo base multimodal de NVIDIA | OpenMDW License Agreement 1.1 | Hugging Face |
| Otros modelos de navegacion vision-lenguaje | no disponible | no disponible | Navegacion robotica | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia del ajuste fino no disponible: la model card solo detalla la licencia OpenMDW 1.1 de los materiales de NVIDIA, por lo que el uso comercial de Compass 1 requiere verificacion previa con el autor.
- Ausencia de datos de entrenamiento y evaluacion: no hay informacion sobre dataset, tokens, sesgos ni resultados de benchmarks, lo que impide estimar fiabilidad fuera del dominio previsto.
- Dominio restringido: el modelo esta especializado en vision-language-navigation; no hay evidencia de capacidades generales de texto, codigo o razonamiento.
- Idiomas no especificados: no se declara cobertura linguistica, por lo que las instrucciones en castellano u otros idiomas no estan garantizadas.
- Riesgo de alucinacion en la percepcion: al tratarse de un modelo visual que produce acciones, los errores de percepcion se traducen directamente en movimientos erroneos; en robotica real conviene anadir capas de seguridad y limites de actuacion.
- Dependencia de un servidor propio: el despliegue documentado pasa por el servidor WebSocket del repositorio de Compass y por `uv`, sin soporte declarado en motores de inferencia estandar.
- Modelo recien publicado: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado el comportamiento en produccion.
- El directorio debe descargarse completo, incluida la carpeta `vae/`, o la inferencia no funcionara.

## Enlaces

- Hugging Face: https://huggingface.co/OpenDriveLab/Compass-1
- Repositorio GitHub de Compass: https://github.com/OpenDriveLab/Compass
- Protocolo WebSocket: https://github.com/OpenDriveLab/Compass#websocket-protocol
- Modelo base NVIDIA Cosmos3-Edge: https://huggingface.co/nvidia/Cosmos3-Edge/tree/f54bf134c1cc77a2decd8f7c1bf1dcf6332b90ac
