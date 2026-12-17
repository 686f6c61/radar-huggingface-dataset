# pallav0101/cyberdef-advisory-verify-qwen3.8-27b

## Resumen

`cyberdef-advisory-verify-qwen3.8-27b` es un conjunto de tres adaptadores LoRA (PEFT) entrenados sobre el modelo base Qwen/Qwen3.8-27B por el autor pallav0101, dentro del proyecto cyberdef-llm (ronda 8). La tarea que resuelven es la verificacion de presencia de fallos condicionada por aviso: dado un aviso de NVD (descripcion de CVE) y una funcion C/C++, el adaptador indica si esa funcion contiene el fallo descrito en el aviso. No es descubrimiento de vulnerabilidades ni deteccion en produccion, sino una tarea de clasificacion binaria evaluada sobre pares de correccion (funcion antes y despues del parche).

El repositorio contiene tres adaptadores (`adv_sft_s0`, `adv_sft_s1`, `adv_sft_s2`) con semillas de entrenamiento 0, 1 y 2, cada uno con `adapter_config.json` y `adapter_model.safetensors` de 318.835.672 bytes. El resultado principal declarado es un AUROC de 0,930 para el ensemble de los tres adaptadores sobre 120 pares auditados por LLM, con intervalo de confianza al 95 % [0,896; 0,962]. El modelo base sin ajustar obtiene 0,8583 en los mismos pares con el aviso, de modo que la ganancia de ajuste es de +0,0716 para el ensemble.

La relevancia actual radica en que se trata de un experimento pre-registrado con controles explicitos (sin aviso, aviso generico, aviso ajeno) y con divulgacion de limitaciones, algo poco comun en adaptadores publicados en Hugging Face. Sin embargo, el propio autor advierte que el intervalo inferior queda por debajo de 0,90, que el margen frente a una heuristica de longitud es fragil y que el fallo peligroso (un veredicto SAFE confiado sobre una funcion que si contiene el fallo) sigue siendo posible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B |
| Parametros totales | No disponible para el adaptador; el modelo base declara 27B en su nombre |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QLoRA durante el entrenamiento; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA) y `adapter_config.json`; tamano de repo 1,0 GB |

## Arquitectura y entrenamiento

El artefacto publicado no es un modelo completo sino tres adaptadores LoRA de rango bajo (PEFT) aplicados sobre Qwen/Qwen3.8-27B. El entrenamiento emplea QLoRA, segun las etiquetas del repositorio (`lora`, `qlora`, `peft`). Cada subcarpeta contiene `adapter_config.json` y un `adapter_model.safetensors` de 318.835.672 bytes; los hashes sha256 de los adaptadores evaluados se registraron antes del test en `acceptance/improve/k8_pins_fresh.json` del commit de registro `06002f72c4224ffc0195c3601456fad7999e6924`.

La tarea se formula como verificacion de presencia condicionada por aviso: la entrada combina una descripcion de aviso NVD y una funcion C/C++, y la salida es una decision sobre si la funcion contiene el fallo del aviso. El conjunto de test se construye a partir de pares de correccion (funcion antes y despues del parche), puntuando cada una por separado. El ensemble combina los tres adaptadores mediante una de tres agregaciones seleccionada a posteriori sobre el conjunto de desarrollo (decision X1, sin correccion por multiplicidad). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion binaria de presencia de fallo en funciones C/C++ dada la descripcion de un aviso NVD.
- Verificacion condicionada por aviso: el rendimiento depende de que se proporcione el aviso correspondiente (AUROC 0,930 en ensemble con aviso propio frente a 0,7426 sin aviso y 0,7517 con aviso generico).
- Procesamiento de codigo C/C++ a nivel de funcion individual, sin contexto de repositorio.
- Generacion de texto como tarea declarada del pipeline (`text-generation`), aunque la evaluacion publicada es de clasificacion.
- Capacidades multilingues: solo ingles (`en`).
- No se documentan soporte de tool calling, function calling, modo thinking, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Triaje de avisos NVD en un flujo de gestion de parches: dado un CVE recien publicado y las funciones candidatas de un repositorio C/C++, el adaptador puede priorizar que funciones contienen el fallo descrito, con un AUROC de 0,930 en el conjunto auditado, para dirigir la revision humana.
- Validacion de parches en revision de codigo: comparar la funcion antes y despues de un commit de correccion y comprobar que el modelo puntua mas alto la version vulnerable que la corregida (lo hace en 115 de 120 pares), como senal auxiliar en pipelines de CI.
- Investigacion academica reproducible: los adaptadores, hashes y pre-registro permiten replicar el experimento y auditar la metodologia, incluidos los controles con aviso generico y aviso ajeno.
- Construccion de conjuntos de datos etiquetados: usar el ensemble como etiquetador debil sobre funciones C/C++ no kernel para generar candidatos que luego se revisan manualmente, teniendo en cuenta el coste de tres pasadas por caso.
- Evaluacion comparativa de adaptadores de seguridad: servir como linea base pre-registrada frente a la cual medir otros enfoques de verificacion de vulnerabilidades condicionada por aviso.
- Filtrado previo en programas de bug bounty: descartar funciones que no corresponden al aviso recibido antes de asignar tiempo de analistas, siempre que se acepte el riesgo de falsos SAFE.
- Docencia y formacion en seguridad defensiva: ilustrar con un caso real de pre-registro, controles y divulgacion de limitaciones como se evalua un modelo de seguridad sin caer en afirmaciones de deteccion en produccion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| AUROC ensemble (3 adaptadores), conjunto auditado, 120 pares | 0,930; IC 95 % por cluster de proyecto [0,896; 0,962] |
| AUROC media de un solo adaptador, conjunto auditado | 0,919 |
| AUROC ensemble, conjunto no auditado, 123 pares | 13957/15129 = 0,923 |
| AUROC modelo base sin ajustar con aviso | 0,8583 |
| Ganancia media de un adaptador sobre base | +0,0605 (percentil 2,5: +0,0308) |
| Ganancia del ensemble sobre base | +0,0716 |
| AUROC ensemble sin aviso | 0,7426 |
| AUROC ensemble con aviso generico | 0,7517 |
| AUROC ensemble con aviso de otro par | 0,7026 |
| Medias de un adaptador sin aviso / generico / ajeno | 0,724 / 0,734 / 0,684 |
| Heuristica de funcion mas corta (W1) | (102 + 3/2)/120 = 69/80; diferencia con ensemble 0,0958, IC emparejado [0,0050; 0,1783] |
| Pares donde el ensemble puntua la vulnerable por encima de la corregida | 115 de 120 (23/24) |
| Kappa entre pasadas de auditoria de etiquetas | 0,655 |
| Pares excluidos por auditoria | 5 de 160 (5 mal etiquetados, 0 inciertos) |

El resultado MET se declaro el 2026-12-16 para la puerta pre-registrada. El autor senala que el extremo inferior del intervalo (0,896) queda por debajo de 0,90, que el margen frente a la heuristica de longitud es fragil (212 de 10.000 remuestreos bootstrap estan en 0 o por debajo) y que la ganancia de ajuste no se demuestra especifica del aviso correspondiente, ya que el ajuste redujo la brecha entre aviso propio y ajeno.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa 318.835.672 bytes por semilla, pero la VRAM depende de la precision y cuantizacion del modelo base Qwen3.8-27B, que no se detallan.
- GPU recomendadas: no disponible. Por el tamano del base (27B) se requeririan GPU de centro de datos o configuraciones multi-GPU, pero no hay datos confirmados en la ficha del modelo.
- Cabe en GPU consumer: no disponible; no se especifica cuantizacion ni requisitos minimos.
- Opciones de despliegue: PEFT con la libreria `peft` sobre el modelo base Qwen/Qwen3.8-27B. No se documentan vLLM, llama.cpp, Ollama ni TGI para estos adaptadores.
- Latencia y throughput: no disponibles. Si se indica que el ensemble cuesta tres pasadas de adaptador por caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyberdef-advisory-verify-qwen3.8-27b (ensemble) | Adaptador LoRA sobre base 27B | No disponible | AUROC 0,930 (120 pares auditados) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| cyberdef-vuln-qwen2.5-* (repos anteriores del mismo autor) | Adaptador sobre Qwen2.5 | No disponible | Resultado principal retirado por el autor | No disponible | Superseded por este repositorio |
| Qwen/Qwen3.8-27B (base sin ajustar) | 27B | No disponible | AUROC 0,8583 con aviso en los mismos pares | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- El extremo inferior del IC 95 % (0,896) queda por debajo de 0,90: MET no establece que el AUROC real sea al menos 0,90.
- El fallo peligroso, un veredicto SAFE confiado sobre una funcion que si contiene el fallo, sigue siendo posible; el modelo no debe usarse como puerta de decision.
- El margen frente a la heuristica de funcion mas corta es fragil (diferencia 0,0958, IC [0,0050; 0,1783], 212 de 10.000 remuestreos bootstrap en 0 o por debajo).
- La ganancia de ajuste no se demuestra especifica del aviso correspondiente: el ajuste redujo la brecha entre aviso propio y ajeno.
- La puerta G5 no separa verificar el fallo de emparejar un nombre de producto o funcion; G4 (aviso generico) es el control de contenido.
- Las etiquetas fueron auditadas por un LLM (Claude Sonnet), no por expertos humanos; kappa entre pasadas 0,655 y 5 de 160 pares excluidos. La exclusion correlaciona con la dificultad.
- La forma del ensemble se eligio a posteriori sobre el conjunto de desarrollo (X1), sin correccion por multiplicidad; el resultado es condicional a esa eleccion y a estos tres adaptadores.
- Alcance limitado: un mes de avisos de un ecosistema, 120 pares en 61 clusters de proyecto, funciones individuales sin contexto de repositorio.
- El brazo de aviso ajeno difiere del brazo propio en aspectos no totalmente controlados.
- Solo ingles; sin soporte multilingue documentado.
- Coste de tres pasadas de adaptador por caso en el ensemble.
- Licencia Apache-2.0 declarada, pero no se detallan restricciones adicionales de uso comercial del modelo base.
- Descargas y likes registrados: 0, lo que indica ausencia de validacion independiente por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pallav0101/cyberdef-advisory-verify-qwen3.8-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper (concept DOI, version 5): https://doi.org/10.5281/zenodo.24206850
- Pre-registro de la ronda 8: https://github.com/pallav0107/cyberdef-llm/blob/06002f72c4224ffc0195c3601456fad7999e6924/acceptance/improve/R8_FRESH_PREREG_2026-12-07.md
- Repositorio del proyecto: https://github.com/pallav0107/cyberdef-llm
