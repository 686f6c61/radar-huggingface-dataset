# ridloabelian/ziswaf-account-classifier-onnx

## Resumen

`ziswaf-account-classifier-onnx` es un clasificador de texto en indonesio desarrollado por el usuario de Hugging Face `ridloabelian` para asignar memorandos de transacciones de finanzas sociales islámicas (ZISWAF: zakat, infak, sedekah y wakaf) a una de ocho categorías contables. Está pensado para la autocodificación contable en ERP Odoo 18/19 con módulos sharia, el enrutamiento de asientos según las normas PSAK 412 (112) y PSAK 109, y la ejecución en navegador o dispositivos edge mediante ONNX Runtime.

No es un modelo de lenguaje generativo: la arquitectura es un pipeline determinista de TF-IDF (n-gramas de palabras 1-2 y de caracteres `char_wb` de 4, con 256 características) seguido de una regresión logística multinomial con normalización L2, exportada a ONNX y a safetensors. El artefacto pesa 10.763 bytes en ONNX y 9.448 bytes en safetensors, con 2.312 parámetros totales según los metadatos del Hub.

Su relevancia radica en que resuelve una tarea de nicho (clasificación contable conforme a la sharia en indonesio) con latencia declarada de 0,0100 ms por muestra en CPU y una precisión declarada del 92,5 % sobre 80 memorandos retenidos. Existe una versión v2 más reciente en `ridloabelian/ziswaf-classifier-v2-onnx`; este repositorio se mantiene por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF determinista (n-gramas de palabras 1-2 y `char_wb` 4) con 256 características + regresión logística multinomial normalizada L2 |
| Parametros totales | 2.312 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clasificador de memorandos; no hay ventana de contexto definida) |
| Tipos de cuantizacion | No disponible (pesos en float32; no se documentan cuantizaciones) |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 10.763 bytes) y safetensors (`model.safetensors`, 9.448 bytes), más `vocab.json`, `label_map.json` y `config.json` |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal clásico, no una red neuronal profunda. El vectorizador combina n-gramas de palabras de orden (1,2) con n-gramas de caracteres `char_wb` de tamaño 4, aplica ponderación TF-IDF sublineal con 256 características y normaliza el vector resultante con norma L2. Sobre esa representación se entrena una regresión logística multinomial con pesos de forma `[8, F]`, sesgo `[8]` y vector `idf` de longitud `F`, todo en float32.

El entrenamiento se realizó sobre el conjunto de datos `ridloabelian/indonesian-ziswaf-standards`, con 240 memorandos de entrenamiento y una evaluación sobre 80 memorandos retenidos con solapamiento nulo de frases entre ambos conjuntos. No se documentan en la información disponible detalles sobre el proceso de etiquetado, la composición exacta del corpus ni técnicas de regularización más allá de la propia regresión logística. La innovación técnica destacable es la doble exportación (ONNX y safetensors) con paridad numérica declarada: la diferencia máxima de probabilidad entre ambas implementaciones es de 1,94e-07.

## Capacidades

- Clasificación de texto en indonesio en ocho clases contables: `wakaf_permanen`, `wakaf_temporer`, `hasil_pengelolaan_wakaf`, `penyaluran_mauquf_alaih`, `penerimaan_zakat`, `penyaluran_asnaf_zakat`, `infak_sedekah_terikat` e `infak_sedekah_tidak_terikat`.
- Enrutamiento directo a códigos del plan de cuentas (CoA) conforme a PSAK 412 (112) y PSAK 109, con cuentas de débito y crédito recomendadas por clase.
- Ejecución determinista en CPU mediante ONNX Runtime, con latencia declarada de 0,0100 ms por muestra.
- Ejecución en navegador o entornos edge, dado el tamaño reducido de los artefactos.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al indonesio; no se declaran otros idiomas.

## Casos de uso

- Autocodificación contable en Odoo 18/19: el clasificador recibe el memorando de la transacción y devuelve la clase ZISWAF, que el módulo sharia traduce a las cuentas de débito y crédito recomendadas según PSAK 412 o PSAK 109, reduciendo la intervención manual en el registro diario.
- Pretriaje de memorandos de donantes en plataformas de recaudación: los textos de donación se clasifican antes de llegar al equipo contable para separar wakaf permanente, wakaf temporero, zakat e infak, y dirigir cada uno al flujo de aprobación correspondiente.
- Copiloto educativo de contabilidad sharia: integrado en una aplicación web estática (como el Space `ziswaf-psak-copilot`), sugiere la clasificación y la norma aplicable a estudiantes y personal de LAZ o Nazhir.
- Ejecución en navegador sin servidor: al pesar menos de 11 KB en ONNX, puede cargarse en una aplicación cliente y clasificar memorandos localmente sin enviar datos financieros a un backend.
- Validación previa en pipelines de auditoría: clasificar lotes de asientos históricos para detectar posibles errores de codificación respecto a la norma antes de una revisión del Dewan Pengawas Syariah.
- Filtrado y enrutamiento en sistemas de gestión documental: separar memorandos de zakat, wakaf e infak en repositorios documentales para alimentar informes segregados por fondo.
- Prototipado rápido de módulos ERP: servir como línea base determinista y reproducible antes de evaluar modelos más complejos en la misma taxonomía.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 80 memorandos retenidos de indonesio (sin solapamiento de frases con los 240 de entrenamiento):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9250 |
| Macro F1 | 0,9261 |
| Latencia mediana por muestra en ONNX Runtime (CPU) | 0,0100 ms |
| Diferencia máxima de probabilidad ONNX vs safetensors (NumPy) | 1,94e-07 |

Desglose por clase declarado por el autor:

| Clase | Precision | Recall | F1 | Soporte |
|---|---:|---:|---:|---:|
| `wakaf_permanen` | 1,0000 | 1,0000 | 1,0000 | 10 |
| `wakaf_temporer` | 1,0000 | 0,9000 | 0,9474 | 10 |
| `hasil_pengelolaan_wakaf` | 0,9000 | 0,9000 | 0,9000 | 10 |
| `penyaluran_mauquf_alaih` | 0,8182 | 0,9000 | 0,8571 | 10 |
| `penerimaan_zakat` | 0,9000 | 0,9000 | 0,9000 | 10 |
| `penyaluran_asnaf_zakat` | 0,8182 | 0,9000 | 0,8571 | 10 |
| `infak_sedekah_terikat` | 1,0000 | 1,0000 | 1,0000 | 10 |
| `infak_sedekah_tidak_terikat` | 1,0000 | 0,9000 | 0,9474 | 10 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; los artefactos ocupan 10.763 bytes (ONNX) y 9.448 bytes (safetensors), por lo que la memoria necesaria es despreciable.
- GPU recomendadas: no requiere GPU; está diseñado para CPU mediante `CPUExecutionProvider` de ONNX Runtime.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (navegador, Raspberry Pi, contenedores ligeros).
- Opciones de despliegue: ONNX Runtime (Python, JavaScript/WebAssembly), carga directa de safetensors con NumPy, y despliegue como aplicación web estática (el autor publica un Space de demostración).
- Latencia y throughput estimados: latencia mediana declarada de 0,0100 ms por muestra en CPU con ONNX Runtime; el throughput no se documenta, pero a esa latencia por muestra el límite práctico lo marcan la tokenización y el I/O.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única referencia del propio autor es la versión v2 (`ridloabelian/ziswaf-classifier-v2-onnx`), de la que no se detallan métricas ni especificaciones en esta información.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ziswaf-account-classifier-onnx` | 2.312 | No disponible | Accuracy 0,9250 / Macro F1 0,9261 (80 memorandos) | Apache 2.0 | Hugging Face |
| `ziswaf-classifier-v2-onnx` | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de clasificación de texto en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Riesgo de alucinación bajo en el sentido generativo (es un clasificador), pero puede asignar una clase incorrecta en memorandos ambiguos o con vocabulario fuera de la distribución de entrenamiento; las clases `penyaluran_mauquf_alaih` y `penyaluran_asnaf_zakat` son las de menor precisión declarada (0,8182).
- Evaluación con solo 80 muestras retenidas (10 por clase), lo que implica intervalos de confianza amplios; las métricas deben interpretarse con cautela.
- Entrenado únicamente en indonesio; no se declara soporte para otros idiomas ni para variantes regionales.
- El modelo no sustituye la gobernanza humana: el autor indica explícitamente que las sugerencias automáticas no deben saltarse al Dewan Pengawas Syariah (DPS), la gobernanza del Nazhir autorizado ni las aprobaciones estatutarias de ruislag en contratos híbridos complejos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantía; conviene revisar las obligaciones de la licencia en producción.
- El repositorio se mantiene por reproducibilidad; el autor recomienda la versión v2 para nuevos desarrollos.
- No se documentan sesgos específicos, pero al ser un modelo TF-IDF entrenado con 240 memorandos, su comportamiento depende fuertemente de la distribución del corpus y puede degradarse con estilos de redacción distintos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/ziswaf-account-classifier-onnx
- Versión v2: https://huggingface.co/ridloabelian/ziswaf-classifier-v2-onnx
- Dataset de referencia: https://huggingface.co/datasets/ridloabelian/indonesian-ziswaf-standards
- Demo interactiva: https://huggingface.co/spaces/ridloabelian/ziswaf-psak-copilot
- Módulos Odoo de wakaf: https://github.com/ridloabelian/waqf-odoo-modules
- Módulos Odoo de zakat: https://github.com/ridloabelian/zakat-odoo-modules
