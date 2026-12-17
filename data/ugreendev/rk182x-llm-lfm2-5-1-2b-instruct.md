# UGREENDEV/RK182X-LLM-LFM2.5-1.2B-Instruct

## Resumen

RK182X-LLM-LFM2.5-1.2B-Instruct es una conversion a formato RKNN del modelo LiquidAI/LFM2.5-1.2B-Instruct, publicada por UGREENDEV para su ejecucion en el acelerador NPU Rockchip RK1828. No se trata de un modelo entrenado desde cero, sino de un derivado cuantizado (w4a16) y empaquetado para el runtime RKNN v1.1.0, con el objetivo de llevar un LLM conversacional de 1,2 mil millones de parametros a hardware embebido con NPU dedicada.

El modelo base, LFM2.5-1.2B-Instruct de Liquid AI, es un transformer pequeno orientado a instrucciones y conversacion. La version de UGREENDEV conserva la naturaleza conversacional y anade una configuracion especifica: cuantizacion w4a16, 8 nucleos NPU y una ventana de contexto declarada de 128.000 tokens (125k) con KVCache en fp16.

Su relevancia radica en que permite desplegar un LLM de ~1,2B en dispositivos con RK1828 sin GPU, algo poco habitual en el ecosistema open source. El repositorio ocupa 1,0 GB e incluye ficheros de licencia, avisos de atribucion, configuracion y sumas SHA-256 para verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM2.5-1.2B-Instruct); empaquetado RKNN para NPU RK1828 |
| Parametros totales | 1,2B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (125k) en la configuracion w4a16-8-128000 |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache fp16 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0); se aplican tambien los terminos de RKNN Toolkit y RKNN Runtime |
| Formato de pesos | RKNN (runtime v1.1.0); tags adicionales: gguf, rknn |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base LiquidAI/LFM2.5-1.2B-Instruct, un transformer de 1,2B parametros. UGREENDEV no aporta detalles sobre el entrenamiento del modelo original en la informacion disponible; el repositorio se limita a documentar el proceso de conversion y cuantizacion a RKNN.

La innovacion tecnica de esta ficha es el propio empaquetado: cuantizacion w4a16 con 8 nucleos NPU, KVCache en fp16 y soporte para inferencia con "shortconv pads=2", un requisito especifico de la implementacion de inferencia. El runtime RKNN v1.1.0 y el driver correspondiente son obligatorios, y se recomienda verificar la version en el dispositivo con `rknn-smi -v` antes de ejecutar. No se documentan datos de entrenamiento, tokens vistos, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Instrucciones y dialogos multi-turno, segun la naturaleza Instruct del modelo base.
- Ventana de contexto amplia: hasta 128.000 tokens declarados en la configuracion principal.
- Ejecucion en NPU RK1828 con 8 nucleos, pensada para dispositivos embebidos.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente conversacional en dispositivo embebido: el modelo puede atender dialogos multi-turno localmente en un RK1828, sin depender de la nube, gracias a su tamano de 1,2B y a la ventana de 128k tokens.
- Automatizacion de atencion al cliente en hardware dedicado: integrado en un dispositivo con NPU RK1828, gestiona conversaciones con contexto largo (hasta 125k tokens) para mantener historial de sesion.
- Procesamiento de documentos largos en el borde: la ventana de 128.000 tokens permite resumir o responder preguntas sobre textos extensos sin fragmentacion agresiva.
- Prototipado de aplicaciones de IA en hardware Rockchip: util para desarrolladores que quieran validar un LLM en RK1828 antes de pasar a produccion.
- Generacion de texto offline en entornos sin conectividad: al ejecutarse en NPU local, es adecuado para dispositivos aislados o con requisitos de privacidad.
- Evaluacion comparativa de cuantizacion w4a16 en NPU: sirve como referencia para medir el impacto de la cuantizacion de 4 bits en calidad y latencia sobre RK1828.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,0 GB; la inferencia se realiza en NPU RK1828 con 8 nucleos y KVCache en fp16.
- GPU recomendadas: no aplica; el modelo esta empaquetado para NPU Rockchip RK1828.
- Compatibilidad con GPU de consumo: no disponible en el formato RKNN; el modelo base LiquidAI/LFM2.5-1.2B-Instruct podria ejecutarse en GPU de consumo en otros formatos, pero no se documenta en esta ficha.
- Opciones de despliegue: runtime RKNN v1.1.0 con driver compatible; verificacion con `rknn-smi -v`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta version.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| RK182X-LLM-LFM2.5-1.2B-Instruct (esta ficha) | 1,2B | 128.000 | RKNN (w4a16) | lfm1.0 | Derivado para NPU RK1828 |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | no disponible en esta ficha | safetensors (presumible) | lfm1.0 | Modelo base original |
| Otros LLM ~1B en RKNN | no disponible | no disponible | RKNN | variable | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Dependencia estricta del hardware: solo soporta el chip RK1828 y requiere el runtime RKNN v1.1.0 y driver compatible.
- Requisito de implementacion de inferencia con soporte para "shortconv pads=2"; sin ello el modelo no funcionara correctamente.
- Los ficheros de una configuracion deben usarse conjuntamente; mezclar versiones puede romper la inferencia.
- Licencia lfm1.0 (LFM Open License v1.0), no Apache 2.0; es necesario revisar los terminos para uso comercial. Se aplican ademas las condiciones de RKNN Toolkit y RKNN Runtime.
- Riesgo de alucinacion propio de un modelo de 1,2B; no se han publicado evaluaciones de calidad en esta ficha.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- No se documentan capacidades de tool calling, agentes ni vision.
- El numero de descargas (92) y likes (0) indica un modelo poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK182X-LLM-LFM2.5-1.2B-Instruct
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
