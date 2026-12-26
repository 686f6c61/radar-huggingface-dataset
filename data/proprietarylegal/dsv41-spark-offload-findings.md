# ProprietaryLegal/dsv41-spark-offload-findings

## Resumen

Este repositorio de Hugging Face no contiene un modelo de lenguaje, sino un conjunto de hallazgos tecnicos y metodologia de benchmarking sobre el despliegue de DeepSeek-V4.1-Flash en dos nodos DGX Spark (GB10) con offload a tarjetas x86 RTX 3090. Lo publica PLI Labs, el brazo de investigacion abierta de Proprietary Legal Intelligence, una organizacion centrada en sistemas de IA para el ambito legal. El material documenta los costes, fallos y limites medidos al mover las busquedas de tipo Engram y el borrador especulativo fuera de los dos nodos DGX Spark.

El estado del proyecto es "retirado": forma parte de una compilacion que ya no se ejecuta y se conserva como registro metodologico. Los datos separan mediciones directas, analisis offline y estimaciones de ingenieria, con especial atencion a la exactitud de las comparaciones y a la contencion de la fabrica de red compartida (TP fabric de Spark frente a trafico de host).

Su relevancia es metodologica: documenta por que las optimizaciones de offload no rinden lo esperado, que mecanismos de sincronizacion evitan bloqueos y corrupcion silenciosa, y que condiciones de aceptacion numerica deben cumplirse antes de activar una optimizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de hallazgos y metodologia, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 327,680 tokens (limite mantenido en despliegue) |
| Tipos de cuantizacion | EXL3 (borrador especulativo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No procede: el artefacto no es un modelo entrenado. El contenido describe una topologia de despliegue con dos nodos DGX Spark (GB10) conectados por TP2, dos RTX 3090 en x86 como borrador especulativo, decodificacion especulativa y un proxy asincrono para las busquedas remotas de Engram.

Los hallazgos tecnicos principales incluyen: el coste de una ronda remota se explica sobre todo por la perdida de solapamiento CPU/GPU y no por la serializacion del cable; en GB10, aparcar un stream mientras un proxy hace llamadas CUDA puede provocar interbloqueo al cargar modulos, lo que se evita con un helper de flags de host sin CUDA y un proceso proxy separado sin torch; el trafico masivo en los enlaces de host puede competir con la fabrica TP de Spark; y el motor base es no determinista en contexto largo, por lo que las comparaciones de frontera, los diagnosticos de prefijo emparejado y los temporizadores de paso directos responden a preguntas distintas y no deben mezclarse. Tambien se documentan resultados negativos (velocidad de enlace, fijacion de CPU, politica de carga de modulos e intervalo de interprete mas corto) y una cota de aceptacion basada en replay exacto de logprobs del objetivo, sustancialmente superior a la estimacion temprana con logit lens.

## Capacidades

- Registro metodologico de benchmarking de offload en hardware heterogeneo (DGX Spark GB10, RTX 3090, NVLink, RDMA).
- Metodologia de exactitud para comparaciones entre motores no deterministas.
- Estimador independiente de cota de aceptacion especulativa con replay exacto de logprobs.
- Guias de seguridad de memoria NVLink (buffers peer fuera de segmentos expandibles de Torch, captura de grafos con stream propio por dispositivo).
- Documentacion de comportamiento ante fallos: caida de workers con vuelta a generacion solo-objetivo y respawn acotado del proxy.
- Estimaciones de ingenieria sobre mejoras de enlace (40 Gb/s frente a 100 Gb/s) y coste de la condicionacion proyectada (unos 25 us de ahorro en cable a cambio de unos 47 MiB de pesos de proyeccion).
- No es un modelo generativo: no ofrece generacion de texto, codigo, tool calling, agentes, vision ni capacidades multilingues.

## Casos de uso

- Planificacion de comparaciones controladas de offload: usar las tablas para disenar experimentos con condiciones aisladas y distinguir medicion directa de estimacion.
- Instrumentacion de la ruta critica: identificar donde colocar temporizadores en el motor (cuello CPU/GPU frente a enlace) antes de optimizar.
- Validacion de seguridad de proxies asincronos en GB10: aplicar el patron de helper de flags de host y proceso proxy sin torch para evitar interbloqueos.
- Diagnostico de corrupcion silenciosa en decodificacion especulativa: aplicar cabeceras privadas y buffers de resincronizacion para deteccionar finalizaciones tardias del proxy.
- Evaluacion de contencion de red: comprobar el impacto del trafico de host sobre la fabrica TP antes de mover carga entre nodos.
- Auditoria de exactitud numerica en contexto largo: separar comparaciones de frontera, diagnosticos de prefijo y temporizadores de paso en informes de rendimiento.
- Recuperacion de servicios: disenar fallback a generacion solo-objetivo y respawn acotado preservando estado de peticion y propiedad de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la informacion disponible. Las cifras presentes son mediciones de ingenieria: una peticion de 184,416 bytes serializa en 36.9 us a 40 Gb/s frente a 14.8 us a 100 Gb/s (ahorro maximo de unos 0.022 ms por ronda de 42.7 ms, aproximadamente 0.05%); una peticion cada 42.7 ms ocupa cerca del 0.09% de la capacidad de 40 Gb/s.

## Requisitos de hardware

- Hardware documentado: dos nodos DGX Spark (GB10) en TP2, dos RTX 3090 en x86 como drafter, enlaces NVLink y RDMA entre nodos.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el material se refiere a DGX Spark (GB10) y RTX 3090.
- Cabida en GPU de consumo: parcialmente, las RTX 3090 actuan como borrador especulativo en x86, no como ejecutor principal.
- Opciones de despliegue: no disponible (no se menciona vLLM, llama.cpp, Ollama ni TGI; se cita un runtime con EXL3 y decodificacion especulativa propia).
- Latencia y throughput: solo cifras parciales de ronda remota (42.7 ms por ronda de ejemplo) y de serializacion en enlace; throughput end-to-end no disponible.

## Comparativa con modelos similares

| Alternativa | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (dsv41-spark-offload-findings) | Hallazgos y metodologia | no aplica | no aplica | apache-2.0 | Hugging Face y GitHub de ProprietaryLegal |
| DGX 2X AmPLIfy (DeepSeek-V4.1-Flash 1214 EXL3, 2x DGX Spark TP2) | Build activo del mismo autor | no disponible | no disponible | no disponible | Hugging Face |
| DGX sPLIce (DeepSeek-V4.1-Flash, 2x DGX Spark, 2x RTX 3090, drafter x86) | Build de referencia del mismo autor | no disponible | no disponible | no disponible | GitHub |

No se dispone de alternativas externas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio esta retirado y no debe tratarse como un instalador automatico ni como una garantia.
- No contiene pesos ni codigo de modelo; es documentacion de resultados y metodo.
- Las estimaciones de ingenieria (mejoras de enlace, condicionacion proyectada) no son mediciones end-to-end y no validan el rendimiento global.
- Las mediciones corresponden a una configuracion concreta (dos DGX Spark, dos RTX 3090, enlaces de host y TP) y no se extrapolan a cargas masivas de transferencia.
- El motor base es no determinista en contexto largo: comparaciones naivas pueden llevar a conclusiones erroneas.
- Sesgos conocidos y riesgos de alucinacion: no aplica al artefacto; si se despliega DeepSeek-V4.1-Flash, deben revisarse las advertencias propias de ese modelo.
- Licencia apache-2.0 para este material; las condiciones de uso del modelo DeepSeek y de las builds asociadas no se detallan en la informacion disponible.
- Los experimentos de mejora de enlace, pinning de CPU, politica de carga de modulos e intervalo de interprete mas corto dieron resultados negativos; no repetirlos sin ajuste.
- Debe verificarse siempre la propiedad de GPU y la conservacion de estado de peticion en mecanismos de respawn.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/dsv41-spark-offload-findings
- Build actual (DGX 2X AmPLIfy): https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Repositorio GitHub de hallazgos: https://github.com/ProprietaryLegal/dsv41-spark-offload-findings
- DGX sPLIce (stack completo): https://github.com/ProprietaryLegal/DGX-sPLIce-DeepSeek-V4.1-Flash-2xDGX-Spark-2xRTX3090-drafter-x86-offload
- Coleccion Hugging Face: https://huggingface.co/collections/ProprietaryLegal/deepseek-v41-flash-on-2x-dgx-spark-x86-offload-6adab604a517b426ded3916e
- Archivo fuente (27 de octubre): https://github.com/ProprietaryLegal/dsv41-offload
- Arnés de medicion: https://github.com/ProprietaryLegal/dsv41-window-harness
- Borrador muestreado: https://github.com/ProprietaryLegal/dsv41-sampled-drafting
- Informe de proyecto (27 de octubre): https://github.com/ProprietaryLegal/pli-labs/blob/main/research/dgx-spark-offload/2026-10-27-status-and-code.md
- Metodo de cota de aceptacion exacta: https://github.com/ProprietaryLegal/dsv41-exact-acceptance-ceiling
- PLI Labs: https://proprietarylegal.ai/labs.html
- Proprietary Legal Intelligence: https://proprietarylegal.ai
