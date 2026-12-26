# ProprietaryLegal/dsv41-remote-dspark-drafter-3090

## Resumen
`dsv41-remote-dspark-drafter-3090` es un paquete de inferencia distribuida publicado por PLI Labs (Proprietary Legal Intelligence) que desacopla el cabezal de predicción DSpark (decodificación especulativa) del modelo objetivo DeepSeek-V4.1-Flash-1017 y lo ejecuta en una GPU RTX 3090 de un host x86, conectada por RDMA a dos nodos DGX Spark con GB10. El objetivo es liberar memoria unificada en los GB10 (unos 5 GiB por nodo: pesos, grafos CUDA, búferes y KV del drafter) y reasignarla al pool de KV del modelo objetivo, ampliando la capacidad de contexto y la concurrencia sin renunciar a la aceleración de la especulación.

El repositorio no contiene un modelo base nuevo, sino un worker en PyTorch con decodificación bit-exacta EXL3 de los expertos K2 del drafter, capas densas K5 y cabezal K6, más un overlay para vLLM que intercepta el speculator mediante `VLLM_DSPARK_REMOTE`. La verificación de los borradores se mantiene en el lado objetivo, y las rutas de seguridad (circuit breaker acotado, validación de posiciones y generaciones, rechazo de tensores sin recibo verificado por hash) están diseñadas para despliegues en producción. El paquete está marcado como retirado del servicio activo y se conserva como referencia del método.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DSpark de 3 capas (mtp.0–2) sobre DeepSeek-V4.1-Flash-1017, cabezal Markov rank-256 con 128 expertos top-3, ventana deslizante 128 y bloque 5; objetivo de 40 capas |
| Parametros totales | No disponible el recuento explícito del drafter (el pack completo consume ~5 GiB de memoria unificada por Spark, incluidos grafos y KV) |
| Parametros activos | 128 expertos top-3 por capa (MoE del drafter); no se detalla el total de parámetros activos |
| Longitud de contexto | Ventana de 128 filas por slot en el drafter; longitud de contexto del modelo objetivo no disponible |
| Tipos de cuantizacion | EXL3 con niveles K2 (expertos), K5 (capas densas) y K6 (cabezal); checkpoint objetivo EXL3 (build `1214-EXL3`) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | No disponible (worker PyTorch con tensores verificados por hash; transporte `ofl` RDMA) |

## Arquitectura y entrenamiento
El drafter DSpark se apoya en un transformer con bloques MoE ligeros (3 capas, 128 expertos top-3, ventana de 128 y bloque de 5) más un cabezal Markov de rango 256. El worker replica el diseño del drafter en una RTX 3090 y ejecuta decodificación EXL3 bit-exacta de sus expertos (K2), capas densas (K5) y cabezal (K6), con grafos CUDA pre-capturados para 1–4 peticiones y todos los valores de `n_out`. La comunicación usa el protocolo `CONTRACT v1.8` sobre el transporte RDMA `ofl`. El overlay en DGX Spark añade un `remote_dspark` speculator y una rama guardada en `spec_decode/__init__.py` de vLLM; el rank 0 recolecta las filas de los taps de las capas 37/38/39 mediante un kernel Triton fusionado, las envía al worker, y difunde los borradores y confianzas al rank 1 tras validar tokens, rango de confianza, formas y generaciones.

No se detalla información sobre datos de entrenamiento, composición del dataset ni uso de RLHF/DPO, ya que el modelo objetivo (DeepSeek-V4.1-Flash) es un checkpoint externo y el paquete publicado se centra en la infraestructura del drafter remoto. Las innovaciones técnicas documentadas son la decodificación especulativa remota con verificación en el lado objetivo, las políticas `shadow`/`resilience`/`capacity`, el circuit breaker con 3 fallos y 256 rondas de cool-down, y el backoff de reconexión acotado.

## Capacidades
- Generación de código asistida en pipelines de LLM servidos con vLLM sobre DeepSeek-V4.1-Flash, con especulación remota para decodificación acelerada.
- Soporte de decodificación especulativa con drafter DSpark remoto sobre RDMA (ESXi/RoCE o similar con `ofl`).
- Modos de política seleccionables: `shadow` (comparación de borradores), `resilience` (fallback al drafter local) y `capacity` (eliminación total del drafter en Spark y reasignación al KV pool).
- Manejo de hasta 4 peticiones concurrentes por slot con grafos CUDA capturados.
- Validación de seguridad: recibo verificado por hash para tensores admitidos, comprobación de posiciones, generaciones y formas antes de consumir borradores.
- Tolerancia a fallos: circuit breaker tras 3 fallos con 256 rondas de espera, backoff de reconexión acotado y salida controlada ante fallo de CUDA para relanzar por systemd.
- Multilingüe, tool calling o razonamiento extendido: no disponibles como capacidades propias del paquete (heredadas del modelo objetivo solo si éste las soporta).

## Casos de uso
- Servicio de contexto largo con concurrencia: usar el modo `capacity` para eliminar el drafter en los GB10 y dedicar los ~5 GiB liberados por nodo al pool de KV, ampliando la capacidad de peticiones simultáneas con contexto extendido.
- Aceleración de decodificación en clústeres híbridos x86 + ARM: desplegar el worker en una RTX 3090 del host x86 y conectar por RDMA a dos DGX Spark para mantener la aceptación de DSpark sin ocupar memoria de los GB10.
- Investigación de especulación remota: usar la política `shadow` para comparar borradores remotos frente a locales y evaluar impacto en aceptación antes de pasar a producción.
- Entornos con requisitos de resiliencia: la política `resilience` con fallback local mantiene la decodificación especulativa aunque el worker remoto deje de responder.
- Cumplimiento y análisis legal sobre documentos extensos: aprovechar el mayor KV pool para prompts de expedientes de varios miles de tokens en un flujo de revisión asistida por el modelo objetivo.
- Integración con vLLM en producción: el overlay permite activar el drafter remoto mediante la variable de entorno `VLLM_DSPARK_REMOTE`, sin modificar el resto del pipeline cuando no está definida.
- Experimentación con cuantización EXL3 del drafter: permitir reproducir decodificación bit-exacta K2/K5/K6 como referencia de validación frente a implementaciones alternativas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor advierte que las cifras históricas sincronizadas miden únicamente el intercambio de memoria y no constituyen un benchmark del cambio asíncrono en producción.

## Requisitos de hardware
- Worker en RTX 3090 (24 GiB) con host x86; el paquete se nombró `rtx-3090` y posteriormente se ejecutó sobre dos RTX 3090 en NVLink.
- Cliente/target en dos nodos DGX Spark con GB10; el drafter original ocupaba ~5 GiB de memoria unificada por Spark.
- Enlace RDMA de baja latencia entre el host x86 y los Spark (transporte `ofl`), complementado con sobrecarga de protocolo `CONTRACT v1.8`.
- VRAM estimada para el drafter remoto: al tratarse de un drafter de 3 capas, la memoria propia es pequeña frente a los ~5 GiB del paquete completo; no se da cifra exacta.
- Opciones de despliegue: vLLM con el overlay y el speculator `remote_dspark` (librería declarada `vllm`); worker como proceso PyTorch con systemd; no se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; el autor indica que la ruta síncrona remota puede ser más lenta en decodificación de un solo flujo y que el beneficio del modo `capacity` es la ampliación del KV pool y la concurrencia.

## Comparativa con modelos similares
| Alternativa | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `dsv41-remote-dspark-drafter-3090` (este paquete) | Drafter DSpark remoto sobre RDMA | 3 capas, 128 expertos top-3 | Ventana 128 del drafter; contexto objetivo no disponible | apache-2.0 | Retirado del servicio activo, conservado como referencia del método |
| `DGX 2X AmPLIfy` | Build sustituto del mismo autor | Drafter en Spark | No disponible | No disponible | Reemplaza al paquete retirado para dos Spark |
| `DGX sPLIce` | Variante x86 offload | Drafter en x86 | No disponible | No disponible | Mismo esquema de offload del drafter |
| DSpark local (en Spark) | Drafter local | 3 capas, 128 expertos top-3 | Ventana 128 | apache-2.0 (asumido del proyecto) | Ocupa ~5 GiB por Spark pero no requiere RDMA |

No se dispone de comparación pública frente a otros drafters de DeepSeek ni frente a especulación estándar (e.g., EAGLE/Medusa) en esta información.

## Limitaciones y advertencias
- El paquete está marcado como retirado y se conserva como registro del método; el autor recomienda `DGX 2X AmPLIfy` para dos DGX Spark.
- No emplear el drafter remoto síncrono como única vía para reducir latencia de un solo flujo: puede ser más lento que el drafter local.
- El recibo por hash es un anclaje de confianza, no una firma criptográfica ni un protocolo de autenticación.
- No asumir que un KV pool mayor equivale a una longitud de contexto cualificada mayor en el modelo objetivo.
- En modo `capacity`, un fallo del worker provoca que las peticiones continúen solo con el objetivo a menor throughput de tokens entregados.
- Las mediciones históricas sincronizadas no representan el cambio asíncrono posterior en producción.
- No se documentan los sesgos, riesgos de alucinación ni idiomas soportados del modelo objetivo; cualquier evaluación en esos aspectos debe consultarse en su model card de DeepSeek-V4.1-Flash.
- Requiere infraestructura específica (RDMA, host x86 con RTX 3090 y DGX Spark) que no está al alcance de un despliegue doméstico estándar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ProprietaryLegal/dsv41-remote-dspark-drafter-3090
- Repositorio del worker y documentación: https://github.com/ProprietaryLegal/dsv41-remote-dspark-drafter-3090
- Build sustituto para dos DGX Spark: https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Variante x86 offload: https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- Colección completa: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-2x-dgx-spark-x86-offload-6adab604a517b426ded3916e
- Transporte RDMA `ofl`: https://huggingface.co/ProprietaryLegal/ofl-rdma-transport
- Archivo de fuentes del 27 de octubre: https://github.com/ProprietaryLegal/dsv41-offload
- Harness de medición: https://github.com/ProprietaryLegal/dsv41-window-harness
- Drafting muestreado: https://github.com/ProprietaryLegal/dsv41-sampled-drafting
- Informe del proyecto del 27 de octubre: https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md
- Sitio del laboratorio: https://proprietarylegal.ai/labs.html
- Sitio corporativo: https://proprietarylegal.ai
