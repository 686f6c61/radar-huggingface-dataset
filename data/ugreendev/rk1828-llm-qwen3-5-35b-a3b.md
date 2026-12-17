# UGREENDEV/RK1828-LLM-Qwen3.5-35B-A3B

## Resumen

UGREENDEV/RK1828-LLM-Qwen3.5-35B-A3B es un paquete de despliegue en formato GGUF/RKNN del componente de generacion de texto del modelo Qwen3.5-35B-A3B, un modelo de mezcla de expertos (MoE) desarrollado originalmente por Alibaba Cloud (Qwen). El repositorio no contiene los pesos originales sin cuantizar, sino artefactos convertidos y cuantizados para ejecutarse sobre el chip RK1828 de Rockchip mediante el runtime RKNN v1.2.0, con cuantizacion w4a16 y KVCache en int4.

La configuracion publicada se divide en cinco segmentos (llm_seg0 a llm_seg4), cada uno con 8 nucleos NPU, una ventana de contexto de 21504 tokens y una tarjeta (card) de despliegue, lo que suma 5 tarjetas en total. El modelo fuente tiene 35B parametros totales en arquitectura MoE, aunque la informacion disponible no detalla cuantos parametros se activan por token.

Su relevancia practica es acotada pero especifica: permite ejecutar un LLM de 35B en hardware embebido Rockchip RK1828 con cuantizacion agresiva a 4 bits, algo orientado a integradores de dispositivos con NPU. La licencia es Apache 2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 21504 tokens (21k) por segmento |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits); KVCache int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF / RKNN (artefactos de despliegue para RK1828) |

## Arquitectura y entrenamiento

El modelo fuente, Qwen3.5-35B-A3B, es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales, segun indica el nombre del repositorio. No se dispone de informacion sobre el numero de parametros activos por token, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

Lo que si documenta el repositorio es el proceso de despliegue: los pesos upstream se convirtieron y cuantizaron a w4a16 (pesos en 4 bits, activaciones en 16 bits) y se particionaron en cinco segmentos (llm_seg0 a llm_seg4), cada uno asignado a 8 nucleos NPU del chip RK1828. La KVCache se almacena en int4, lo que reduce el consumo de memoria durante la generacion. El runtime requerido es RKNN v1.2.0. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, segun la etiqueta "conversational" del repositorio.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere integracion con APIs compatibles con OpenAI u otros formatos de endpoint.
- Razonamiento, codigo y matematicas: no disponible (no se documenta en la informacion proporcionada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible. El repositorio solo cubre el componente de generacion de texto.

## Casos de uso

- Despliegue en dispositivos embebidos con NPU Rockchip RK1828: el paquete esta disenado especificamente para ejecutar un LLM de 35B en hardware con NPU de bajo consumo, lo que permite integrar generacion de texto en dispositivos IoT, electrodomesticos o equipos industriales sin depender de la nube.
- Asistentes conversacionales locales en dispositivos: la etiqueta "conversational" y la ventana de 21k tokens permiten mantener conversaciones multi-turno con contexto amplio en un dispositivo fisico.
- Integracion via endpoints compatibles: al estar marcado como "endpoints_compatible", puede conectarse a frameworks que consumen APIs tipo OpenAI, facilitando su uso en pipelines existentes.
- Prototipado de inferencia en hardware Rockchip: util para equipos que evaluan el rendimiento de LLMs en NPUs RK1828 antes de decidir una integracion en producto.
- Verificacion de integridad en produccion: el repositorio incluye sumas SHA-256 (SHA256SUMS) para validar los artefactos antes del despliegue, un caso de uso practico en pipelines de CI/CD de dispositivos.
- Evaluacion comparativa de cuantizacion w4a16: sirve como referencia para medir la degradacion de calidad de un MoE de 35B al cuantizarlo a 4 bits en NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: el despliegue requiere 5 tarjetas (cards) y 5 segmentos, cada uno con 8 nucleos NPU del chip RK1828. No se indica la memoria total necesaria en GB.
- GPU recomendadas: no aplica; el paquete esta orientado exclusivamente a chips Rockchip RK1828 con runtime RKNN v1.2.0.
- Compatibilidad con GPU consumer: no disponible; no esta pensado para GPU NVIDIA/AMD.
- Opciones de despliegue: runtime RKNN v1.2.0 sobre RK1828. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| UGREENDEV/RK1828-LLM-Qwen3.5-35B-A3B | 35B (MoE) | 21504 tokens | Apache 2.0 | Hugging Face, solo para RK1828 |
| Qwen/Qwen3.5-35B-A3B (upstream) | 35B (MoE) | no disponible | Apache 2.0 | Hugging Face, pesos originales |
| Otros paquetes RKNN de LLM | no disponible | no disponible | no disponible | no disponible |

El unico comparable claro es el modelo upstream Qwen/Qwen3.5-35B-A3B, del que este repositorio deriva. La diferencia principal es el formato: el upstream ofrece pesos sin cuantizar para GPU/servidor, mientras que este paquete ofrece artefactos w4a16 optimizados para RK1828. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- El repositorio no contiene pesos estandar utilizables en GPU; solo artefactos RKNN para RK1828 con runtime v1.2.0. No es portable a otros hardware.
- La cuantizacion w4a16 y la KVCache int4 pueden degradar la calidad de generacion respecto al modelo upstream; no se documenta la magnitud de esa degradacion.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma.
- La licencia Apache 2.0 permite uso comercial, pero se debe retener la licencia y las atribuciones del modelo upstream (Alibaba Cloud). El software Rockchip Runtime y SDK se distribuye bajo sus propios terminos, separados de la licencia del modelo.
- El repositorio tiene muy baja adopcion (252 descargas, 0 likes) y fue creado en noviembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento continuo.
- No se documentan capacidades de tool calling, agentes ni multilingues, por lo que no debe asumirse su disponibilidad en produccion.
- El nombre del modelo en la model card (LLM-Qwen3.5-35B-A3B-T20) difiere ligeramente del ID del repositorio (RK1828-LLM-Qwen3.5-35B-A3B), lo que puede generar confusion en la integracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UGREENDEV/RK1828-LLM-Qwen3.5-35B-A3B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Documentacion en chino: README_CN.md dentro del repositorio
- Configuracion de despliegue: Qwen3.5-35B-A3B-w4a16-8-21504-normal-kv-int4-5cards/ dentro del repositorio
