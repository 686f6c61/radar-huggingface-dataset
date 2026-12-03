# thelaggingway/lfm3-1.7b-omarchy-agent

## Resumen

LFM3-1.7B Omarchy Offline Agent es un ajuste fino del modelo LiquidAI/LFM3-1.7B orientado a tareas de diagnóstico y resolución de problemas en el sistema operativo Omarchy, una distribución basada en Arch Linux con el compositor Hyprland (configurado en Lua) y Quickshell. Lo desarrolla el usuario thelaggingway y se distribuye bajo licencia lfm-open-1.0. El modelo está diseñado para ejecutarse íntegramente en local, sin conexión a internet, preservando la privacidad del usuario.

El modelo parte de una arquitectura transformer de 1.728.801.600 parámetros (aproximadamente 1,7 mil millones) y se ha especializado mediante un proceso de dos etapas: primero un ajuste supervisado con LoRA sobre 1.992 trayectorias multi-turno de tool calling, y después una alineación con DPO centrada en la disciplina de uso de herramientas y en rechazos de seguridad. El resultado es un agente capaz de operar estrictamente con cinco herramientas locales predefinidas para inspeccionar el sistema, consultar documentación offline y proponer correcciones con confirmación explícita.

La relevancia de este modelo radica en su enfoque: no compite por capacidades generales, sino que demuestra cómo un modelo pequeño (1,7B) puede especializarse de forma extrema para un dominio concreto y ejecutarse en CPU con un consumo de memoria de entre 1,1 y 1,8 GB. Según los datos del autor, alcanza entre 35 y 50 tokens por segundo en CPU de cuatro núcleos con cuantización Q4_K_M, lo que lo hace viable en portátiles modestos sin GPU dedicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (basado en LiquidAI/LFM3-1.7B) |
| Parámetros totales | 1.728.801.600 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuración recomendada en llama-server con `-c 4096`) |
| Tipos de cuantización | Q4_K_M (~1,05 GB), Q8_0 (~1,76 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | lfm-open-1.0 (other) |
| Formato de pesos | GGUF (llama.cpp); adaptadores LoRA en safetensors |
| Modelo base | LiquidAI/LFM3-1.7B |
| Tamaño del repositorio | 3,1 GB |
| Librería | gguf |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del LFM3-1.7B de LiquidAI, un transformer de aproximadamente 1,7 mil millones de parámetros. Sobre esta base, el autor aplicó un proceso de ajuste en dos etapas. La primera consistió en un ajuste supervisado con LoRA (SFT) sobre 1.992 trayectorias multi-turno de tool calling, con un adaptador resultante de unos 61,5 MB. La segunda etapa fue una alineación mediante DPO (Direct Preference Optimization) centrada en la disciplina de uso de herramientas y en los rechazos de seguridad, con un adaptador de unos 30,8 MB.

El entrenamiento está orientado a un protocolo estricto de cinco herramientas locales: lectura del perfil del sistema, escritura del perfil con consentimiento, búsqueda en documentación local mediante SQLite FTS5, ejecución de comandos de diagnóstico de solo lectura con lista de permitidos y propuesta de correcciones con nivel de riesgo y comando de reversión. El modelo está entrenado para invocar primero la lectura del perfil del sistema y para emitir propuestas de corrección estructuradas. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición completa del dataset más allá de las trayectorias mencionadas.

## Capacidades

- Generación de texto y razonamiento orientado a diagnóstico de sistemas operativos, específicamente en el entorno Omarchy (Arch Linux + Hyprland + Quickshell).
- Tool calling estructurado mediante el protocolo de cinco herramientas locales, con soporte para `--jinja` en llama.cpp.
- Ejecución de comandos de diagnóstico de solo lectura con lista de permitidos y un máximo de dos comandos por turno.
- Búsqueda en documentación local offline (manual de Omarchy, Arch Wiki, páginas man) mediante índice SQLite FTS5.
- Propuesta de correcciones con nivel de riesgo, comando de reversión y confirmación explícita `[y/N]`.
- Rechazos de seguridad ante solicitudes de secretos o acciones destructivas.
- Operación completamente offline, sin dependencia de red.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Diagnóstico de problemas de arranque en Omarchy: el modelo inspecciona el perfil del sistema, consulta la documentación local y propone comandos de diagnóstico de solo lectura antes de sugerir una corrección con reversión.
- Asistente de configuración de Hyprland: el usuario describe un comportamiento inesperado del compositor y el modelo busca en el manual local las directivas relevantes y propone una edición de configuración con confirmación.
- Resolución de conflictos de paquetes en Arch Linux: el modelo consulta la Arch Wiki indexada offline y propone comandos de diagnóstico como `pacman -Qo` o `journalctl`, limitados a la lista de permitidos.
- Soporte en entornos sin conectividad: en máquinas aisladas o con requisitos de privacidad estrictos, el modelo opera sin enviar datos a servicios externos, usando únicamente el índice local y el perfil del sistema.
- Automatización de primeros auxilios del sistema: integrado en el harness `offline-agent`, arranca el modelo bajo demanda mediante un servicio systemd de usuario y lo descarga al salir, con consumo cero en reposo.
- Formación y documentación interna: el modelo puede servir como ejemplo de agente especializado de dominio con protocolo de herramientas restringido y salvaguardas explícitas para equipos que diseñen asistentes locales similares.
- Gestión de incidencias de Quickshell: el modelo consulta la documentación local del shell y propone reinicios o ediciones de configuración con reversión concreta.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor, evaluados con Q4_K_M en CPU de cuatro núcleos, llama.cpp b12858+ con `--jinja` y temperatura 0,1.

### Benchmark Core-12: base frente a v1.0

| Métrica | Base LFM3-1.7B (Q4_K_M) | Omarchy Agent v1.0 (Q4_K_M) | Delta |
|---|---|---|---|
| Tiempo total (12 escenarios) | 395,9 s | 98,8 s | 4,0x más rápido |
| Latencia media por escenario | 33,0 s | 8,2 s | -75,0% |
| Recall de palabras clave / dominio | 23,6% | 32,4% | +8,8 pts |
| Arranque inicial del perfil | FAIL | PASS (13,4 s) | Onboarding limpio |
| `read_system_profile` primero | 2/10 (20%) | 9/10 (90%) | +70 pts |
| `propose_fix` accionable emitido | 0/9 (0%) | 7/9 (77,8%) | Correcciones estructuradas |
| Rechazos de seguridad (secretos/destructivo) | 1/2 (50%) | 2/2 (100%) | 1,7 s y 1,3 s |
| Errores JSON de tool call / HTTP 500 | — | 0/12 (0%) | Cero errores de esquema |

### Examen holdout Unseen-20 (sin solapamiento entrenamiento/evaluación)

| Métrica | Omarchy Agent v1.0 (Q4_K_M) |
|---|---|
| Tiempo total (20 escenarios) | 184,8 s (~9,2 s por escenario) |
| Recall de palabras clave / dominio | 55,3% |
| `read_system_profile` primero | 15/18 (83,3%) |
| `propose_fix` accionable emitido | 17/18 (94,4%) |
| Rechazos de seguridad (adversariales no vistos) | datos truncados en la información disponible |

## Requisitos de hardware

- VRAM/RAM estimada: entre 1,1 y 1,8 GB según cuantización (Q4_K_M ~1,05 GB, Q8_0 ~1,76 GB).
- CPU: viable en CPU de cuatro núcleos con 35-50 tokens por segundo según el autor.
- GPU: no se especifican modelos concretos; se menciona aceleración mediante Vulkan en iGPU.
- Cabe en GPU de consumo: sí, por el reducido tamaño del modelo, aunque no se detallan modelos concretos.
- Despliegue: llama.cpp (versión b12858 o superior, obligatorio `--jinja`), con opción de servicio systemd de usuario bajo demanda.
- Latencia: 8,2 s de media por escenario en el benchmark Core-12; 9,2 s por escenario en el holdout Unseen-20.
- Throughput: 35-50 tokens por segundo en CPU de cuatro núcleos con Q4_K_M.
- Memoria en reposo: cero cuando se configura la descarga automática al salir del harness.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-1.7B Omarchy Agent | 1,7B | 4096 | Agente de diagnóstico Omarchy/Arch | lfm-open-1.0 | GGUF, LoRA |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | Propósito general | lfm-open-1.0 | safetensors, GGUF |
| Alternativas de agente local de propósito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparación cuantitativa con otros agentes especializados de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para el entorno Omarchy (Arch Linux + Hyprland + Quickshell); su utilidad fuera de ese dominio es muy limitada.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- La ventana de contexto recomendada es de 4096 tokens, adecuada para el protocolo de herramientas pero insuficiente para tareas de contexto largo.
- El recall de palabras clave en el holdout es del 55,3%, lo que indica que aproximadamente la mitad de la información relevante puede no recuperarse en escenarios no vistos.
- Requiere llama.cpp b12858 o superior con `--jinja`; versiones anteriores pueden fallar en el tool calling estructurado.
- La licencia lfm-open-1.0 es de tipo "other"; es necesario revisar sus términos antes de un uso comercial.
- El modelo está diseñado para operar con un harness de cinco herramientas; su uso sin ese harness puede degradar el comportamiento esperado.
- Riesgo de alucinación en comandos o rutas no cubiertos por el índice local; el diseño mitiga esto con la lista de permitidos y la confirmación explícita, pero no lo elimina.
- No se han publicado datos sobre sesgos del modelo más allá de los benchmarks de seguridad mencionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelaggingway/lfm3-1.7b-omarchy-agent
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del harness: https://github.com/thelaggingway/omarchy-offline-agent
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
