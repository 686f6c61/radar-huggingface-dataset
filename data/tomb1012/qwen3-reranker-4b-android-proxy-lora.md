# tomb1012/qwen3-reranker-4b-android-proxy-lora

## Resumen
`tomb1012/qwen3-reranker-4b-android-proxy-lora` es un adaptador LoRA de PEFT sobre el modelo base Qwen/Qwen3-Reranker-4B, desarrollado por el usuario tomb1012. Su objetivo es clasificar expedientes estáticos de APKs Android (resumen de manifiesto y binarios, perfil ligero de call-graph y flujo de datos entre endpoints, y las funciones Java y C/Go descompiladas con mayor atención) y discriminar SDKs encubiertos de proxy residencial frente a aplicaciones benignas con mucho tráfico de red.

El adaptador se entrenó con 1.336 APKs y 518 componentes conectados, con 785 proxies de 78 familias de SDK y 551 ejemplos no proxy, e incorpora datos de contexto de call-graph y roles de endpoints. Su relevancia práctica radica en la detección de proxyware en Android, un vector emergente de monetización de ancho de banda y tráfico de salida para terceros, con protocolos de alerta automática y cola de revisión. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3-Reranker-4B (transformer con LoRA PEFT); r=16, lora_alpha=32, módulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3-Reranker-4B (tamaño 4B declarado en el ID) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT LoRA en safetensors, entrenado en bf16 |

## Arquitectura y entrenamiento
El adaptador se construye sobre Qwen/Qwen3-Reranker-4B, un modelo Qwen3 de 4.000 millones de parámetros orientado a reranking, al que se aplica un LoRA con rango 16 y alpha 32 cuyos módulos objetivo cubren las proyecciones de atención y MLP del transformer. Se entrenó en bf16 con suavizado de etiquetas de 0,02 para calibración. El pipeline de datos combina dos fases: en la etapa 1, un MIL de atención con doble rama y compuertas sobre representaciones NetRes 768/512 reserva slots para primitivas de red genéricas y selecciona funciones por norma residual de una PCA de subespacio limpio, alcanzando un AUROC de 0,8559 y un PR-AUC de 0,9001 en validación cruzada agrupada de 3 folds; en la etapa 2, los expedientes incorporan alcanzabilidad por disparadores (BOOT_RECEIVER, APP_ONCREATE, BG_SERVICE, VPN_SERVICE, UI_ACTIVITY, JNI_EXPORT), recuentos de roles de endpoint y contexto de callers/callees a un salto.

El entrenamiento incluye aumento por caída de cabecera (50 % expediente completo, 35 % solo código sin manifiesto y 15 % cabecera neutral con código) y normalización de nombres de función ofuscados (`sub_0x...` a `FUN_ADDR`) para evitar atajos. Los negativos difíciles excluyen explícitamente stubs de empaquetadores comerciales (Ijiami, 360 Jiagu, Bangcle, Legu), CDN de IPTV/P2P, clientes Tor de salida, cachés locales, SDK de DLNA/mirroring, trampolines de hooking, bibliotecas de red estándar y clientes VPN de usuario legítimos (OpenVPN, WireGuard, Blokada, tun2socks, ByeDPI, Cloudflare WARP).

## Capacidades
- Clasificación binaria de expedientes estáticos de APK Android como proxy residencial encubierto frente a aplicaciones benignas con mucho tráfico de red.
- Detección de agentes de monetización de ancho de banda y túneles SOCKS5/HTTP CONNECT/backconnect de destino arbitrario.
- Análisis de código descompilado Java y C/Go con contexto de call-graph de un salto.
- Extracción de roles de endpoint: vpn_tun, loopback_bind, dynamic_connect, net_fed_dynamic_connect y remote_relay_loop.
- Evaluación de alcanzabilidad por disparadores de arranque y componentes de fondo.
- Funcionamiento en modo sin manifiesto (solo código) gracias al aumento de datos.
- Clasificación por lotes en pipelines de soporte a la detección.
- No dispone de capacidades generativas de texto general, tool calling, agentes ni visión según la información disponible.

## Casos de uso
- Vetting de aplicaciones en tiendas de terceros: clasificar cada APK antes de su publicación y priorizar alertas automáticas con umbral de 0,90 y cola de revisión con umbral de 0,50.
- Detección de proxyware en parques corporativos móviles: analizar los APKs instalados en flotas BYOD y revisar los casos marcados para confirmar SDKs de proxy residencial.
- Análisis de seguridad en equipos de respuesta a incidentes: procesar expedientes de APKs sospechosas con contexto de call-graph para identificar componentes de salida de tráfico.
- Investigación de fraude publicitario y tráfico anómalo: localizar SDKs que implementan relays hacia destinos arbitrarios que no coinciden con los negativos conocidos como CDN o cachés locales.
- Detección de proxy en televisiones y TV boxes: aplicar el modelo a un segmento específico con un AUROC de holdout de 0,9104 y 0 falsos positivos con umbral alto en 50 aplicaciones limpias.
- Filtrado de falsos positivos en pipelines de empaquetadores: comprobar stubs de Ijiami y similares para reducir alertas de protecciones legítimas (máxima puntuación de 0,0637 en los stubs com.szdq.*).
- Triaje de familias nuevas de SDK: usar el modo code-only y la cola de revisión para priorizar análisis manual de familias no vistas (13/27 con alerta automática y 18/27 en cola en el conjunto de 5 familias excluidas).
- Enriquecimiento de datasets de seguridad: generar etiquetas preliminares para construir corpus de entrenamiento y evaluación de detectores de proxy en Android.

## Benchmarks y rendimiento

| Conjunto (`159` APKs no vistos) | Proxies / Limpias | Stage-1 AUROC | AUROC combinado (PR-AUC) | Alerta automática completo (`>=0.90`) | Alerta automática solo código (`>=0.90`) | Alerta consensuada (`min>=0.90`) | Cola de revisión (`>=0.50`) |
|---|---:|---:|---:|---|---|---|---|
| Solo móviles | 39 / 45 | 0,8598 | 0,8778 (0,9155) | 31/39 (79,5 %), 0/45 FP | 29/39 (74,4 %), 0/45 FP | 28/39 (71,8 %), 0/45 FP | 33/39 (84,6 %), 2/45 FP |
| Solo TV-box | 25 / 50 | 0,9024 | 0,9104 (0,8570) | 15/25 (60,0 %), 0/50 FP | 13/25 (52,0 %), 0/50 FP | 13/25 (52,0 %), 0/50 FP | 18/25 (72,0 %), 1/50 FP |
| Todos los APKs | 64 / 95 | 0,8771 | 0,8910 (0,8947) | 46/64 (71,9 %), 0/95 FP (precisión 100 %) | 42/64 (65,6 %), 0/95 FP (precisión 100 %) | 41/64 (64,1 %), 0/95 FP (precisión 100 %) | 51/64 (79,7 %), 3/95 FP (precisión 94,4 %) |

En familias de SDK completamente nuevas (27 APKs en 5 familias excluidas del entrenamiento), la tasa de alerta automática completa es de 13/27 (48,1 %), la de solo código de 10/27 (37,0 %) y la de cola de revisión de 18/27 (66,7 %). En la comprobación de stubs del empaquetador Ijiami en lote de 4 no se registraron falsos positivos de nivel 1 (máxima puntuación 0,0637 en com.szdq.*).

## Requisitos de hardware
- VRAM estimada en inferencia: el adaptador añade un sobrecoste pequeño al modelo base de 4B; en bf16 se requiere aproximadamente 8-10 GB de VRAM, no confirmado en la información disponible.
- GPU recomendadas: no disponibles en la ficha; para un modelo de 4B en bf16 es habitual usar A100, H100 o RTX 4090.
- GPU de consumo: probablemente cabe en tarjetas de 16-24 GB en bf16, aunque no se proporcionan mediciones específicas.
- Opciones de despliegue: carga mediante PEFT y Transformers (`PeftModel.from_pretrained` sobre `Qwen/Qwen3-Reranker-4B`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- El adaptador ocupa 0,2 GB en el repositorio; se necesita además el modelo base.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tomb1012/qwen3-reranker-4b-android-proxy-lora | 4B (base) + LoRA | No disponible | AUROC de holdout 0,8910; PR-AUC 0,8947; 71,9 % de detección con 0 falsos positivos en alerta automática | Apache 2.0 | Hugging Face, 38 descargas |
| Qwen/Qwen3-Reranker-4B | 4B | No disponible | No disponible | No disponible | Hugging Face |
| Otros detectores de proxy en Android | No disponible | No disponible | No disponible | No disponible | No disponible |

La ficha solo proporciona el modelo base Qwen/Qwen3-Reranker-4B como referencia; no se dispone de datos comparativos de otros detectores específicos de proxy en Android.

## Limitaciones y advertencias
- Sesgos y cobertura: el conjunto de entrenamiento se limita a 1.336 APKs, 78 familias de SDK y 2.486 componentes conectados; el rendimiento cae en familias nuevas (48,1 % de alerta automática completa).
- Riesgo de falsos negativos: en TV-box la alerta automática completa es del 60,0 % con umbral 0,90, frente al 79,5 % en móviles.
- Riesgo de falsos positivos en la cola de revisión: 3/95 falsos positivos en la cola con umbral 0,50 (precisión 94,4 %).
- La evaluación depende de una extracción estática previa de manifiesto, binarios, call-graph y código descompilado; el modelo no analiza el APK directamente.
- La licencia Apache 2.0 se declara en el repositorio, aunque la ficha no aporta términos específicos sobre el uso del adaptador en producción.
- El modelo es un clasificador de texto/reranking especializado; no está destinado a generación general, agentes ni tool calling.
- No se declaran idiomas soportados ni longitud de contexto; no se recomienda asumir capacidades multilingües.
- Los umbrales (0,90 y 0,50) están prebloqueados en la evaluación; cambiarlos exige recalibrar los falsos positivos y las tasas de detección.

## Enlaces
- Repositorio del modelo en Hugging Face: https://huggingface.co/tomb1012/qwen3-reranker-4b-android-proxy-lora
- Dataset complementario: https://huggingface.co/datasets/tomb1012/android-residential-proxy-embeddings
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
